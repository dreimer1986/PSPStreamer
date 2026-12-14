import tempfile
import time
import unittest
from pathlib import Path
from psp_streamer.offline import OfflineQueue

class RetentionTests(unittest.TestCase):
    def test_expiry_preserves_work_recent_downloads_and_reserves(self):
        with tempfile.TemporaryDirectory() as root:
            q = OfflineQueue(root, None, None, None, None, retention_seconds=3600)
            now = time.time()
            for i, state in enumerate(['ready', 'encoding', 'queued', 'error', 'cancelled', 'ready', 'ready']):
                key = f'{i:032x}'
                q.jobs[key] = dict(job=key, state=state, created=now-7200)
                (Path(root)/key).mkdir()
            q.jobs[f'{5:032x}']['updated'] = now
            q.jobs[f'{6:032x}']['cache_owner'] = 'reserve'
            q.cleanup_expired(now)
            self.assertEqual(set(q.jobs), {f'{i:032x}' for i in [1, 2, 5, 6]})

    def test_active_transfer_and_restart(self):
        with tempfile.TemporaryDirectory() as root:
            q = OfflineQueue(root, None, None, None, None, retention_seconds=3600)
            key = 'a'*32
            q.jobs[key] = dict(job=key, state='ready', created=time.time()-7200)
            q._save(q.jobs[key])
            with q.download(key):
                q.cleanup_expired(time.time()+7200)
                self.assertIn(key, q.jobs)
            restored = OfflineQueue(root, None, None, None, None, retention_seconds=3600)
            restored.cleanup_expired(time.time()+100)
            self.assertIn(key, restored.jobs)
            restored.cleanup_expired(time.time()+7200)
            self.assertNotIn(key, restored.jobs)

    def test_disabled_retention_keeps_old_job(self):
        with tempfile.TemporaryDirectory() as root:
            q = OfflineQueue(root, None, None, None, None)
            q.jobs['a'*32] = dict(job='a'*32, state='ready', created=0)
            q.cleanup_expired()
            self.assertEqual(len(q.jobs), 1)
