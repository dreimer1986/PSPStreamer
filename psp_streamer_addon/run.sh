#!/usr/bin/with-contenv bashio
set -euo pipefail
export MEDIA_ROOTS=/media
export PSP_STREAMER_STATE_DIR=/data
export PSP_STREAMER_LEGACY_STATE_DIR="${HOME}/.cache/psp-streamer"
export PSP_STREAMER_DOWNLOAD_DIR=/data/downloads
if bashio::config.has_value 'download_retention_hours'; then
    export PSP_STREAMER_DOWNLOAD_RETENTION_HOURS="$(bashio::config 'download_retention_hours')"
else
    export PSP_STREAMER_DOWNLOAD_RETENTION_HOURS=1
fi
export PSP_STREAMER_RADIO_DIR=/data
export PORT="$(bashio::config 'port')"
export MAX_TRANSCODES="$(bashio::config 'max_transcodes')"
export PSP_STREAMER_PASSWORD="$(bashio::config 'password')"
export PSP_STREAMER_TLS_CERT="$(bashio::config 'tls_cert')"
export PSP_STREAMER_TLS_KEY="$(bashio::config 'tls_key')"
bashio::log.info "Starting PSP Streamer on port ${PORT}; media root is /media (read-only)."
exec python3 -m psp_streamer.server
