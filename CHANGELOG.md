# Changelog

## Home Assistant add-on 0.1.83

- Add configurable expiry for server-side offline downloads (default one hour;
  zero disables expiry), including existing packages. Protect active transfers
  and conversions and preserve source media and client-side files.

## Additional unreleased changes

- Combined 0x6D1 TV-cable test package: rebuild PSPStreamer, its USB bridge,
  PSPConsolizer and its overlay bridge, StreamerOC and FuSa 0.29. Shared
  recognition covers automatic scan choice and both overlay paths. Preserve
  user configuration; no firmware/server/FTP changes or latency-fix claim.

- FuSa Fullscreen 0.29 test candidate: recognize Sony TV source mode 0x6D1
  (480x272) in the shared interlace policy, allowing manual/automatic zoom
  and game-mode redirection. Log cable and source details before rejection.
  Reporter composite validation remains pending; rendering and cadence unchanged.

- FTP 0.6 staged-start candidate: replace the boot-time FTP service with a
  small loader and load PSPStreamFTPService.prx only after stable XMB readiness.
  Keep the existing INI and single plugin entry; log delayed module load/start
  results. The 0.5 delay alone did not fix the reported cold-boot shutdown.
  Hardware validation remains pending; FTP transport and firmware unchanged.

- FTP 0.5 startup-hardening candidate: wait for stable, ready VSH/PAF before
  allocating buffers or issuing USB RPCs; reject an unavailable buffer address.
  User isolated a cold-boot shutdown to FTP-enabled configurations. Hardware
  confirmation of the cause/fix is still pending; no transport changes.

- TV cable test candidate: add field-packed 480i presentation for composite /
  S-video and component interlaced in PSPStreamer and FuSa Fullscreen 0.28.
  Add app scan selection, field-aware polling/presentation overlays in
  Consolizer and StreamerOC, PSP-2000 composite-game activation and relative
  FuSa paths for Go storage. Preserve LCD/component-480p rendering and audio
  timing. New cable/model combinations await reporter hardware validation.

- PSPStreamFTP 0.4 confirmed working on hardware and promoted to its own regular
  release folder/ZIP. StreamMaster 0.3.26 includes FTP transport in every
  distributed firmware variant; generic ESP32 variants remain UNTESTED.
  FTP is optional, disabled by default, VSH-only and limited to the Memory Stick.

- FTP 0.4: validate CWD/CDUP by opening the directory, not by requiring
  normal stat attributes on the Memory Stick device root. Add a regression
  test with root Getstat deliberately unavailable. Firmware unchanged.

- FTP 0.3: fix LIST/MLSD/SIZE byte counts without the PSP Sysclib unsigned
  64-bit printf path; test zero, small, FAT-limit and full uint64 values.
  Reject extra idle control sessions explicitly instead of letting FileZilla
  time out. Document the per-site single-connection setting. Firmware unchanged.

- FTP 0.2: investigate the reported VSH startup shutdown (no FTP status file).
  Move INI/filesystem work off the module-loader thread, delay initialization
  by 20 seconds, move large scratch buffers to user RAM and reduce the kernel
  stack from 16 to 8 KiB. Record startup stages. Hardware confirmation pending;
  the available old Consolizer log does not establish the crash's cause.

- Add an isolated, opt-in VSH FTP test plugin with INI credentials and passive
  access to the Memory Stick root only. A separately packaged Onju firmware
  adds bounded incoming TCP sockets; standard release firmware is unchanged.
  Includes staged uploads, cancellation, download resume and targeted host
  integration tests. Hardware validation pending; trusted-LAN plain FTP only.
- XMB animation playback, PSPStreamer startup and cold-start TV switching
  confirmed working by the user; earlier pending notes below are historical.

- Fix the automatic TV long-press deadline starting before blocking log writes:
  cold-start logs showed 3.3 seconds consumed before injection, leaving only
  2.7 seconds held. Arm the full six seconds after the final pre-press log write.
- Add on-demand per-background XMB animations in `PSPConsolizer/animations/`,
  with a bounded two-bank cache and native-surface lifetime tracking. Keep the
  legacy single animation and static fallback. Multi-app loading and playback
  confirmed by the user; initial disk-loading delay is expected.
- Include a PC converter in the Consolizer package: video plus read-only
  EBOOT/PIC1 input produces an automatically named `.xba`; configurable duration,
  resolution and frame rate, looping short sources and explicit RAM validation.
- Keep the automatic TV Screen-button hold uninterrupted by diagnostic/asset
  I/O and USB maintenance; transient display queries no longer release it.
  Confirm external mode before release, retaining a bounded six-second timeout.
- Double the XMB city animation from 6 to 12 fps within the existing 8 MiB
  frame-bank limit (256x144 rather than 320x180); refresh timing after I/O.
- Implement optional animated VSH backgrounds in Consolizer, default enabled
  via `xmb_animation=1`, with a separate checksummed city-loop asset. Native
  PIC1/EBOOT fallback remains independent of the plugin. Guarded 6.61 PAF
  texture binding, destruction tracking and immutable user-RAM frames avoid
  drawing over XMB menus or rewriting live textures. First animation confirmed
  on hardware; smoother follow-up build pending testing. No claim of universal
  firmware/application compatibility.
- Extend Consolizer's INI read buffer to 4 KiB so the documented settings and
  comments, including the new background option, do not truncate later options.
- Move StreamerOC and Consolizer overlay pixel backups out of kernel RAM into
  on-demand user RAM. This addresses codec-module allocation failure 800200D9
  with both overlays enabled. Allocation failure disables only the affected OSD;
  no kernel-memory fallback. Confirmed working by the user on 2026-10-09.
- Add disabled-by-default, read-only VSH module capture (`xmb_probe=1`) for the
  optional animated-background investigation. No animation renderer, display
  hooks or texture modifications are added by this diagnostic.
- Harden XMB capture after the first partial hardware run: model-aware RAM
  bounds, empty-segment handling, rejected-layout logging and continued capture
  of remaining modules. All six PAF/game-menu/VSH segments are now verified.
- Add an optional, default-off 6.61 background texture observer
  (`xmb_texture_probe=1`). Records fingerprints and surface metadata through
  two guarded image-loader call sites, preserving original loading behavior.
  Hardware observation succeeded: PSPStreamer's PIC1 identified by its exact
  size/fingerprint and the padded/swizzled surface layout traced. No animation
  renderer or texture writes yet; lifetime and GE synchronization remain open.

- Release 2.5 summary: [system optical audio, smoother TV gaming and cyberpunk
  XMB](docs/RELEASE_2.5.md). Prior PSP/plugin/S/PDIF tests were accepted by the
  user on 2026-10-09; older pending-test notes below are historical snapshots.
- Add native animated ICON1.PMF and ATRAC3 SND0.AT3 with matching static artwork;
  XMB hardware test pending. No animated full-screen background hook is shipped.
- Replace the 1,994-line landing README with a concise project overview; move
  installation/configuration, building and earlier notes to separate documents.

- Consolizer: withdraw the early VSH optical startup after a cold-boot shutdown
  report; restore the established two-second loader delay. GAME/POPS timing
  and audio transport are unchanged. Boot-sound completeness remains limited
  by startup/USB/receiver readiness.

- FuSa Fullscreen 0.27: remove the 100 ms fallback refresh cap for persistent
  framebuffers, which limited GTA VCS movie output to about 10 fps. Existing
  VBlank pacing, snapshot checks and output ceiling remain unchanged.
- Consolizer: correct failed-start detection when a short startup sound precedes
  a permanent stall. Require lack of audio progress rather than zero lifetime
  captured blocks. GTA cold-start cause still requires the thread snapshots.

- Consolizer: reduce optical STATUS traffic while fully drained; new audio
  packets still bypass the idle deadline. No playback clock or priority change.
- Add bounded, report-only GAME startup diagnostics for no-frame/no-audio
  stalls, preserved per title across successful launches. GTA VCS cold-start
  cause is not yet established; this build gathers thread waits/module state.

- Consolizer optical PCM: native SRC rates now go directly from the capture
  ring to USB packets, removing the intermediate PCM copy. Unity-volume capture
  and USB packet assembly use at most two contiguous copies across ring wrap.
  No extra RAM, clock or scheduling changes; GTA SRC audio confirmed, smoothness
  of this optimization still requires a hardware comparison.

- Consolizer: verified SRC/Output2 PCM capture for games that switch away from
  the normal mixer, with native 32/44.1/48 kHz output, lower-rate conversion and
  a SRC-only 32 KiB ring. Sony pacing remains untouched; hardware test pending.
- Hide unused MP3 quality in optical playback options (LCD, TV and web).
  Offline conversion retains its own quality selection. Report the PSP output
  mode to the web, including idle state and the "Use PSP setting" option.
- Log player entry/return errors and AVC bridge initialization: the latest
  failed-playback reports contained successful metadata but no start/error code.

- PSP Consolizer: defer VSH overlay allocation, hook attachment and drawing by
  five seconds after service initialization, leaving the startup sound alone.
  Both overlay modes and always-on are covered; controller/audio startup and
  GAME/POPS overlay timing are unchanged. VSH startup fix confirmed on hardware.

- PSP Consolizer optical PCM: restart the DMA watchdog deadline when a new
  audio burst is accepted after the previous output has fully drained. Applies
  to GAME, VSH and POPS; existing backlogs still time out. Prevents false stall
  recovery after silent intervals. Hardware verification pending.
- VSH-only opt-in capture counters distinguish mixer callback gaps/repeated DMA
  halves from USB scheduling delays. No sample dumps or extra audio buffers;
  startup crackling remains under investigation.

- PSP Consolizer optical PCM: prioritize the dedicated transport worker
  (0x18 instead of 0x28) to reduce starvation during busy game menus and VSH
  startup. Existing waits, yields, buffers and Sony mixer behavior are unchanged;
  hardware verification pending.
- Rumble examples: add user-confirmed EU Mortal Kombat: Unchained and Street
  Fighter Alpha 3 MAX health profiles; examples remain disabled by default.

- PSP game rumble: up to 16 independent named rules per matching game, with
  per-rule gates/history/cooldowns and strongest-active-effect mixing. GUI and
  cheat imports support multiple addresses per title; legacy unnamed rules
  remain compatible. Title matches still override paths. No game-memory writes.
- PSPStreamer plugin settings: expose the system-wide Consolizer S/PDIF PCM
  switch, separate from player output/passthrough; restart the game/PSP to apply.

- PSP Consolizer: opt-in PCM timing diagnostics separate USB submission,
  reply-callback arrival and worker resumption, with five-second thread runtime,
  preemption and stack-headroom samples. No buffer, priority or playback changes.

- PSP Consolizer optical PCM: batch up to 960 stereo frames in the existing
  USB packet, reuse WRITE status replies, and increase the ESP playback target
  from 2048 to 3072 frames (startup reserve 1536 to 2304). Trim only near capture
  exhaustion instead of dropping large blocks during normal jitter. No larger
  kernel allocation or firmware change; POPS/GAME/VSH listening tests pending.

- PSP Consolizer: accept the observed 6.60 API version for the verified POPS
  capture path, alongside 6.61. Persistent logs identified the version filter
  as the sole layout rejection. All machine-code and callback checks remain;
  audible POPS output still awaits hardware verification.

- PSP remote autoplay: use the cancellable preparation worker for the final
  Stop/Play check instead of a one-second blocking request; log that phase
  separately. Keep pending commands authoritative and stream/subtitle budgets
  unchanged. Remove the now-unused legacy HTTP helper.
- PSP Consolizer: preserve the latest PS1 diagnostic run in `loader-pops.log`
  and `last-pops.log`, so a later file manager or VSH launch cannot erase it.
  Diagnostic change only; POPS optical audio remains under investigation.

- PSP Consolizer: separate early POPS manager-hook installation from user-module
  validation at callback setup; retry incomplete layouts on module-start events
  and record the exact rejection fields. No live ME reset or GAME/VSH changes;
  audible POPS output still requires hardware verification.

- PSP Consolizer: move POPS capture preparation ahead of delayed USB startup,
  with a chained pre-start hook for later-loaded POPS modules and a versioned,
  reference-held producer/consumer handoff. Both PRX files must be updated.
  Fixes the confirmed late-install design; hardware audio test remains pending.

- PSP Consolizer: first signature-checked POPS Media Engine PCM capture test.
  Intercept initial callback setup, retain the original generator, and forward
  samples through a bounded user-memory ring into the existing optical PCM
  worker. No live ME reset, no new ESP firmware, and no change to GAME/VSH
  capture. POPS startup timing and sound remain pending hardware verification.

- PSP Consolizer: trace the reference POPS Media Engine audio output path;
  add a bounded read-only capture of the running POPS manager for runtime
  signature verification. No unverified POPS audio hook or firmware change.

- PSP Consolizer: read-only POPS audio probe v2 retries delayed audio-module
  discovery, distinguishes missing modules from rejected memory layouts, and
  records bounded module/thread inventories. The working PCM mirror and ESP
  firmware remain unchanged; this diagnoses POPS silence, not yet fixes it.

- StreamMaster 0.3.25 / PSP Consolizer: remove temporary ESP runtime/HTTP
  diagnostics and their PSP queries; retain the validated game PCM path.
  Repeated Soul Calibur and three other game tests succeeded (lobby stutter
  remains). Enable VSH/POPS normal-mixer testing without bypassing driver
  validation or claiming SRC/Output2 support.

- StreamMaster 0.3.24 / PSP / Consolizer: bounded runtime diagnostics over USB
  and optional read-only WLAN HTTP retrieval after USB failure. Include audio
  DMA gaps, USB errors, BT transitions and heap counters. Consolizer also logs
  PCM-thread stack headroom and PSP kernel memory; diagnostic HTTP allocation
  is guarded. This is instrumentation, not a confirmed fix for game-audio stalls
  or rare PSP shutdowns.

- PSP Consolizer game PCM: defer Memory Stick diagnostics to the existing
  controller service through a bounded queue. Capture overflow no longer
  closes optical output for a two-second retry; trim excessive stale capture
  backlog instead. Log worker/USB delays and discarded frames for hardware
  verification. No firmware, Sony mixer-clock or VSH/POPS changes.

- PSP Consolizer: allocate the 144 KiB download pipeline only when needed,
  reserving it when PSPStreamer takes USB ownership and releasing it after
  USB shutdown has drained callbacks. Games retain controller/PCM support
  without this unused kernel-memory reservation. Addresses observed memory
  pressure; Soul Calibur save-dialog freeze fix awaits hardware confirmation.

- PSP Consolizer: experimental normal-mixer stereo PCM mirror to Onju S/PDIF,
  enabled with `audio_mirror=1` (default off). Signature-guarded 6.61 game path,
  bounded capture ring and separate USB worker; original PSP audio/timing
  preserved. Soul Calibur playback test pending; POPS/SRC and long-term clock
  compensation are not yet supported. Existing StreamMaster 0.3.23 is reused.

- PSP Consolizer: opt-in read-only system-audio probe (`audio_probe=1`, also
  requiring `report=1`). Capture the running audio driver's text/signature
  evidence and normal/SRC queue activity per title. No audio hooks or game
  S/PDIF output yet; a hardware trace is required before the capture stage.

- StreamMaster 0.3.23: retain the bounded optical DMA/ring resources across
  media changes to avoid repeated ESP_ERR_NO_MEM startup failures. Stop still
  disables output; reopen resets sessions, queued data and clock configuration.
- PSP / server 0.1.81: consistently label the circle button O in StreamMaster
  menus and web keyboard help. Optical playback confirmed by the user;
  server-triggered next-track regression fix awaits hardware verification.

- PSP / StreamMaster 0.3.22 / server 0.1.80: batch optical PCM into 20 ms
  packets, increase PSRAM-only buffering, reduce interrupt-lock work and
  status polling. Show actual server audio output in video controls/music;
  retain the established timestamp sync and standard PSP audio path.

- StreamMaster 0.3.21: reduce optical audio's internal DMA buffering from
  18 KiB to 6 KiB to address the logged S/PDIF startup allocation failure.
  Preserve channel-status continuity and all network/USB buffer sizes.

- StreamMaster 0.3.20 / PSP: detailed S/PDIF startup diagnostics, bounded
  BUSY retry on audio open, and PSRAM-backed temporary silence preparation.

- StreamMaster 0.3.19: postpone automatic Bluetooth reconnection to sleeping
  controllers during substantial TCP/TLS transfers and a 30-second quiet grace
  period. Manual connections and incoming reconnections remain available.
  Firmware-only diagnostic fix; controller-standby playback test pending.

- PSP / server 0.1.79 / StreamMaster 0.3.18: opt-in Onju V3 TOSLINK audio,
  stereo PCM, AC-3/DTS core passthrough and explicit conversion fallback.
  Audio output selection in PSP settings/CFG and web remote; a shared media
  timeline and ESP DMA completion reports drive optical A/V synchronization.
  Existing PSP DAC, Xbox, browser and offline formats stay unchanged.
  Network media files only initially; hardware verification is pending.

- Xbox 0.7.3: record audio service gaps, minimum pre-refill queue depth,
  starvation and DMA halt events to investigate intermittent syllable repeats.
  No audio timing, decoding or synchronization changes in this diagnostic build.

- StreamerOC: experimental 472–500 MHz target range in INI/title rules and
  plugin settings, with an 18-denominator PLL ramp and restoration path.
  500 requests approximately 499.5 MHz; hardware stability is untested.
  Existing targets and defaults remain unchanged.

- PSP / server 0.1.78: optional Dolby Surround and Pro Logic II matrix downmix
  for streaming and offline conversion, selectable in the PSP settings and web
  remote. Stereo remains the default; audio rate and timestamp synchronization
  are unchanged. Home Assistant app includes the same server and web changes.

- Xbox 0.6.5: fix MilkDrop preset-load assertion in the SDK's unimplemented
  strtof. Reuse musl's floating-point conversion through a string adapter;
  cover exponents, end pointers, range errors and preset loading in focused tests.

- Xbox 0.6.4: fix 0.6.3's virtual/physical framebuffer-pointer assertion on
  stopping effects; stop audio DMA before GPU/network cleanup. Add a shared
  row-cached opaque presentation scaler for Monkey, MilkDrop and Spectrum,
  retaining the existing render resolution and preset algorithms.

- Xbox 0.6.3: remove hidden full-menu rendering under fullscreen music, limit
  effect texture transfers to the visible rectangle, explicitly return HAL
  scanout after GPU teardown and log visualization stop stages. Serial inspection
  of the reported black screen showed completed playback cleanup and an active
  SDL render loop; console recovery/performance still need verification.

- Xbox 0.6.2: correct NV2A color/depth DMA contexts for custom offscreen buffers;
  size depth storage and pitch for the widest composition target. Fix the
  reported zeta-buffer limit error; add target-switch command regression checks.

- Xbox 0.6.1: implement missing SDK `exp2*` / `expm1*` math functions used by
  Monkey and audio smoothing. Fix the photographed startup assertion without
  disabling assertions or changing shared formulas. Add numerical regression
  checks and a link-map audit for unimplemented SDK math objects.

- Xbox 0.6.0 test build: reuse the PSP Monkey/MilkDrop engines through an NV2A
  adapter, including presets, live transitions, persistent options, flight,
  combat, scores and native controller rumble. Bounded offscreen targets avoid
  full-HD feedback buffers. Console rendering/performance need verification;
  PSP source and playback timing remain unchanged.

- Xbox 0.5.0 / server 0.1.76: dashboard-default EN/DE UI; shared favorites,
  cross-provider search, editable playlist with repeat/shuffle; MP2 bitrate
  settings and higher-resolution artwork. Unify Xbox/PSP web playback controls
  without mixing their mailboxes. Separate HACS 0.2.0 Xbox entity with artwork,
  position and controls; retain the existing PSP entity identity. PSP playback
  and timing are unchanged. Local subtitle rendering remains deferred.

- Xbox 0.4.6 / server 0.1.75: web video-resolution selection for all six sizes,
  optional client default, browser persistence and music/PSP isolation. Prevent
  audio completion counters/sample clock from regressing after a DMA stall.
  Episode autoplay is now confirmed; full-HD decode throughput remains limited.

- Xbox 0.4.5 / server 0.1.74: allow bounded 1 MiB MPEG packets for complex
  1080p I pictures (formerly 256 KiB); preserve original stream errors. Docker
  and HA use the same transport. End-of-track audio uses a silent DMA completion
  marker, preserving real sample PTS and clean-EOF-only autoplay.
- Xbox 0.4.2–0.4.4: NV2A YUY2 presentation with repaired startup ownership,
  two-row MMX packing, partial GUI copies and bounded text caching; substantial
  speedup confirmed on console. Correct 1080i field geometry, also confirmed.
  PSP rendering and synchronization remain unchanged.

- Xbox 0.4.1: fix runtime output changes returning to the dashboard. Supply
  the missing SDL Xbox window-destruction callback, retaining the pinned
  upstream backend, and log each output transition/recovery stage. Build first;
  a focused test reproduces the upstream failure and checks five recreations.

- Xbox 0.4.0 / server 0.1.73: libmpeg2 with Pentium III MMX/MMXEXT, real
  picture PTS and explicit final-frame drain for clean autoplay. MPEG-2 is
  default; MPEG-1 remains selectable. Six encoding sizes through 1080p,
  anamorphic SD, 16:9/4:3 TV shape, live cable-compatible output switching
  with confirmation/rollback, optional Dolby Surround/Pro Logic II downmix.
  Build with -O3/LTO; do not change console clocks, EEPROM or PSP playback.
  HD performance and receiver matrix decoding still require hardware tests.

- Xbox 0.3.2 / server 0.1.72: reuse the PSP FFT analyzer and spectrum painter
  unchanged, including band counts, dB gain, palettes, whole LEDs and peak hold.
  Add in-app server editing/testing with masked password and recovery backup,
  debug toggle, next-episode countdown and fullscreen progress bar. Make the
  web target selector global and connect Xbox to the main remote/status view.

- Xbox 0.3.1 / server 0.1.71: on-screen transport/chapter menu, persistent
  spectrum settings, separate Xbox web remote with expiring commands and
  current playback status. Fix seek/log number formatting; increase DMA audio
  reserve and move routine log writes out of the playback thread. Console
  verification of the reported rare audio stalls remains pending.

- Xbox 0.3.0 / server 0.1.70: readable track languages, persisted playback
  preferences, source resume, next/previous, chapters, same-title reconnect,
  compact help/info, bounded provider artwork, shared favorites/history rows,
  radio playback and a 24-band music spectrum. Native 0.2.5 video/audio is
  confirmed on hardware; the new feature set awaits its combined console test.
- Browser and Xbox report progress/pause/stop to Plex/Jellyfin and shared
  history without consuming or replacing PSP remote commands. Separate client
  keys and ordered reports protect concurrent clients and late unload messages.
- Browser automatically advances at clean EOF (optional), with language-based
  track carry-over. Sequential video can cross seasons of the same series on
  all clients: provider season metadata, or numbered files/DLNA season folders.
  Explicit provider playlists, folder shuffle and music album boundaries stay
  unchanged. Browser season transition was verified in Chromium.
- Xbox preview 0.2.5: avoid nxdk's assertion-only `strtod` stub when reading
  media duration; support decimal/exponent durations and report SDK assertions
  over serial as well as on screen and in the log.
- Xbox preview 0.2.4: fix the serial-debugger-confirmed startup access violation
  in nxdk PDCLib's suppressed string scan; parse HTTP status lines explicitly.
  Add optional Linux serial KD diagnostics and build-specific symbol maps.
  PSP playback and server transcoding are unchanged.
- Xbox preview 0.2.3: initialize controllers before GUI/network workers,
  deduplicate connection events, restore Back-to-dashboard during loading
  and playback, and capture SDK assertions. Hardware startup retest pending.
- Xbox preview 0.2.2: expose catalog loading before worker startup and add
  stage diagnostics for the post-network-init stall; live catalog/parser
  check passes on host, console diagnosis remains pending.
- Fix Xbox black startup: explicitly enqueue viewport before clip changes in
  the pinned SDL backend after temporary text textures are freed. Initialize
  audio only on playback; log startup stages and rendering assertions.
- Server 0.1.69: prepare Jellyfin text subtitles via its API for browser/Xbox
  burn-in, preserving ASS styles; restore source subtitle time when seeking.
  Aharen-san S01E01 with German ASS starts in the browser test in ~2.3 s.
  PSP encoding and subtitle overlay delivery remain unchanged.
- Extend the confirmed Xbox connection preview into a player test build:
  receiver theme, analog VU meters, library, track/subtitle selection, music,
  video, pause/resume, seek and fullscreen. Separate MPEG-1/MP2 output carries
  real PTS; video follows the AC97 sample cursor. Server 0.1.68 required;
  console playback verification pending. PSP paths unchanged.
- Add a separate browser playback target with fragmented H.264/AAC video,
  MP3 audio/radio, selected tracks/subtitles, seek and pause/resume; isolate
  browser controls and encoder cleanup from PSP status/commands. Same code
  in Docker and Home Assistant server 0.1.67.
- Add a buildable native nxdk original Xbox connection preview (controller,
  RAM report, authenticated server health/library diagnostics), plus porting
  requirements. Connection preview confirmed on hardware; playback added above.

- Consolidate release packaging: one current folder/ZIP per app or plugin,
  one StreamMaster package with current 0.3.17 Onju/S3/S2 hardware variants,
  verified embedded versions and file hashes. Archive historical test copies
  outside the published release; preserve generic UNTESTED labels.
- Add optional damage-scaled game rumble with a configurable full-power
  threshold (120 HP default), motor cap and pulse range (60–500 ms default).
  Stronger hits can upgrade running pulses without queued effects; preserve
  fixed-mode profiles and use integer-only float-health decoding in the plugin.

- Add optional PSP game hit rumble: read-only health profiles by title ID/path,
  edited in PSPStreamer, with integer/float types, optional pointer/battle flag,
  range checks, finite pulses and cooldown. Soul Calibur ULES01298 confirmed
  by the user. Add guided CWCheat-line / PPSSPP RetroArch-result import, with
  explicit type/full-health confirmation and disabled drafts; never run cheats.
  See `psp-controller/RUMBLE.md` for setup and import limitations.
- Add Monkey hull collision damage (player 30%, enemy 60%) and independently
  adjustable native bass/beat and impact rumble, both off by default. Reuse
  the existing StreamMaster motor channel without extra network polling.

- Rename all Consolizer plugin files, configuration paths and ARK entries to
  PSPConsolizer; keep the unrelated StreamMaster app transport name unchanged.
- Add per-controller PS/Home learning with firmware 0.3.13, preserving existing
  bonds and mapping storage. Update English/German help for StreamMaster,
  Wi-Fi profiles, Bluetooth learning, Home and VSH USB hand-off.

- Add explicit VSH USB release/resume (physical NOTE + Volume Down, 2 s) so
  Consolizer can yield the port for PC memory-stick access.
- Add controller Start + Select (1 s) as a bounded, system-only PS/HOME pulse;
  `home_combo=0` disables the shortcut. No ESP firmware update required.

- Recheck VSH USB activation after startup instead of trusting a stale started
  flag; log state transitions and preserve the previous plugin launch's logs.

- Reuse an already-running idle USB bus in VSH without stopping another
  component's bus on shutdown. Keep active USB functions protected.
- Add Consolizer `report=0` to disable both loader and runtime diagnostic writes.

- Pack the two-color overlay history in both StreamerOC and PSP Consolizer
  into one bit per pixel, preserving original framebuffer pixels losslessly.
  Save about 107 KiB in StreamerOC and 72 KiB for Consolizer's three backups.
  Re-enable optional Consolizer features for hardware testing after the
  overlay-off Soul Calibur regression test passed.

- Remove unconditional Consolizer overlay backup allocation from kernel BSS;
  disabled overlays now allocate no pixel backups, polling uses one backup.
  Add kernel-memory diagnostics for the ongoing game/network regression test.

- Add PSP Consolizer: PSP-wide controller
  input, optional VSH/POPS, connection/name/battery diagnostics, cooperative OC
  presentation overlay and optional cable-gated Sony TV activation. New modes
  require hardware testing; the initial Soul Calibur input test passed.

- Consolidate the validated StreamMaster release: Onju firmware
  0.3.10-bt-qio80-iram with QIO80, CPU 240 MHz and PSRAM 80 MHz; 8 KiB/four
  outstanding requests are now the PSP default, with legacy negotiation intact.
- Fix bulk startup hazards through preallocated terminator space and a fully
  posted receive window. Confirm repeated starts, manual cancellation and a
  complete verified download at 747.5 KiB/s (two-request baseline: 700.5 KiB/s).
- Display/log the full firmware version and preserve per-request USB failure
  details. Keep checksum verification and all existing timeout bounds.
- Remove the temporary 8x4 build switch; archive superseded test/fallback
  packages outside the release folder. No additional IRAM speedup is claimed.

- Add an opt-in server-side next-N unwatched episode reserve, persistent language
  preferences and a bounded, explicitly owned cache; preserve manual downloads.
- Add the optional Plex account Watchlist with exact local GUID mapping, keeping
  it separate from the episode playlist. Server/Add-on version: 0.1.66.

- Monkey flight: alternate drone/turret spawns with higher fallback positions
  for drones; retain one pending spawn without rerolling the requested type.
- Add the Astro Shield pickup with a green honeycomb glow: fly through for
  +66 shield points, capped at 100. Embed its 42-triangle mesh and small texture.
- Reuse the player's particle explosion for enemy kills.
- Add an optional model-2 autopilot ship to normal Monkey visualization, without
  activating gameplay or changing the camera. Disabled by default.

- Add web Play next, compact Plex/Jellyfin shelves on PSP, persistent per-series
  language/subtitle preferences and an optional cancellable next-video countdown.
- Add floor-hovering waypoint drones using non-player ships and inverted colors,
  retaining bounded combat, firing rate, damage and scoring rules.
- Confirm previous recovery, StreamMaster profile and flight tests; generic
  ESP32-S2/S3 images remain untested. New conveniences await PSP feedback.

- Prevent network-recovery failures from advancing the playlist: track clean
  music EOF separately from transport failures, reject premature video ends,
  and recheck reader errors after queue waits and worker teardown. Recovery
  clears stale end-of-media state; successful natural completion still advances.

- Flight: enemies destroyed after exactly three shots; enemy fire interval
  500 ms with player damage unchanged at 10. Disable Square visualization
  switching throughout the Easter egg and use the prepared turret model.
- StreamMaster 0.2.9 restores pre-0.2.8 checksum/copy code after a slower hardware
  run; earlier transport, storage and SHA improvements remain intact.
- Monkey: retain at most one missed enemy spawn, retry once per second with
  hull-sized clearance on uneven terrain; show selected ship in the flight menu.
- StreamMaster 0.2.8: exact-compatible unrolled FNV checksums and skip empty
  ring-wrap copies; retain current buffering and scheduling defaults.
- Monkey flight: seven selectable ships, bounded stationary enemy encounters,
  yellow blaster projectiles (player 500 ms, enemy 750 ms), 10-point projectile
  damage, barrel-roll protection and 100-point kill rewards. Import all supplied
  GLBs with CC-BY credits; prepare but do not spawn the turret model.
- Add an isolated VAAPI Main/CABAC test-package generator with a software control,
  shared production FLV/MP3 timing, header checks and PSP offline manifests. No
  production encoder changes; Intel encoding and PSP validation pending.
- Offline SHA-256: use a 16-word rolling schedule with grouped rounds to reduce
  schedule storage and loop overhead. Reference digest/state tests pass; PSP
  verification-speed comparison pending. Transport and TLS remain unchanged.
- PSP offline downloads: move periodic diagnostic card writes to a bounded,
  dedicated writer so reception can continue. Join and drain on exit; retain
  double-buffered media writes and full read-back verification. Add separate
  write-submission, reporting and log-I/O timings; StreamMaster firmware unchanged.
- StreamMaster 0.2.7: internal 8 KiB reply pool and pointer queues remove repeated
  full-buffer PSRAM copies/clears. Larger comparison buffers are allocated on
  demand; default USB DMA starts at 8 KiB. PSP app and hash optimization unchanged.
- StreamMaster 0.2.6 fixes USB-startup RAM pressure introduced in 0.2.5: bulk
  queue storage/workspaces explicitly use PSRAM; DMA and queue controls stay internal.
- StreamMaster 0.2.5: negotiated 8/16/32 KiB read profiles with 1/2/4 requests
  (maximum approximately 64 KiB per group), retaining 8 KiB/two by default and
  legacy fallback. Add ESP queue, checksum, copy and USB transfer timing.
- Batch offline SHA-256 compression with one work-buffer wipe per batch; preserve
  full Memory Stick read-back, the expected digest and the library's TLS path.
  Performance remains subject to on-device comparison.
- Batch recovery logs during offline transfers, overlap reception with bounded
  asynchronous card writes and prefetch verification reads while hashing. Full
  on-card SHA-256 verification and committed-prefix resume remain enabled.
- Add opt-in download bottleneck timings for receive, storage, verification and
  per-socket StreamMaster read-ahead/ESP occupancy without extra USB queries.
- Report StreamMaster firmware capability bits and kernel driver probe results
  to distinguish legacy firmware from driver negotiation failures.
- StreamMaster 0.2.4: two outstanding 8 KiB bulk replies, negotiated legacy
  fallback, FIFO host scheduling and reduced payload copies through buffer swaps.
- Pipeline StreamMaster bulk reads through asynchronous PSP USB begin/finish
  operations. One speculative block per socket, one USB transaction in flight,
  generation-checked delivery, and synchronous fallback for older bridge drivers.
  ESP firmware 0.2.3 remains compatible; update the PSP USB PRX with the app.
- StreamMaster 0.2.3: larger TCP receive window/mailbox and finer socket-worker
  scheduling; PSP uses faster active read retries with retained idle backoff.
  Add five-second file-download progress diagnostics for throughput comparison.
- Reuse matching queued, running and intact completed offline conversions instead
  of creating duplicates; distinguish server queue waiting from conversion on PSP.
- Downloads now share playback's nonblocking connection/send/receive handling,
  including native WLAN would-block retries. Debug logs record download phases,
  HTTP status, transport results, byte counts, resume offsets and elapsed time.
  Playback behavior, download idle deadlines and resumable storage are unchanged.
- LED spectrum uses whole, single-color segments and grid-aligned peak markers;
  configure 8..32 vertical LEDs per bar (default 20) without changing FFT bands.
- Spectrum color presets (Original, Rainbow, Classic VU, Ice, Fire), optional
  LED segments and time-based peak hold; persistent settings for LCD/TV,
  windowed/fullscreen, with incremental rendering and unchanged audio analysis.
- Normalize FFT analyzer height to a fixed -60..0 dBFS range; adjustable
  display-only gain (-24..+24 dB), without changing MilkDrop values or volume.
- Desktop FFT mode now gives Monkey its reference input filtering, frequency
  groups, history and adaptive beat detector; retain the light-mode detector.
- Optional desktop MilkDrop music analysis; retain the light 12-band default.
- Select 12/24/32/48/64 FFT analyzer bars independently for LCD and TV, windowed or fullscreen,
  with persistent in-app settings and no restart required.

## Unreleased — since 1.8

Summary of 36 commits after tag `1.8`, through `9011a1d` (server/add-on 0.1.61).

### Playback and reliability

- Fixed network-worker resource leaks and socket cleanup, improving long-session
  stability and folder browsing responsiveness.
- Added cancellable stream recovery, WLAN reassociation and clean restarts for
  recoverable AVC errors; bounded stalled DNS and subtitle preparation.
- Reduced remote-control polling overhead and corrected short button presses.
- Improved startup feedback, persistent diagnostic history and server-side
  transport diagnostics; fixed START-to-exit in local storage.

### Library, playlists and remote control

- Added DLNA sources and cover artwork for the web, PSP and Home Assistant.
- Added Plex/Jellyfin alternative media versions and external subtitle support.
- Added provider-wide Continue Watching, recently added, unwatched and collection
  views, with list/cover switching; Jellyfin also includes Next Up.
- Added a persistent shared music/video playlist with per-entry track choices,
  reorder/remove controls, repeat off/one/all and independent playlist shuffle.
- Added favorites, recent history, resume positions, server profiles, sleep/file
  limits and local-download inventory/free-space checks on the PSP.
- Added shared web favorites/history/resume and cross-source media search.
- Added a virtual PSP controller and remote text entry in the web interface.
- Restored current playback controls across browser sessions; added adjacent-file
  detail navigation without interrupting playback.
- Added provider-supported intro/credits controls and chapter navigation.
- Preserved media-server settings across container updates and kept Docker/HA
  server features aligned.

### Visuals and flight mode

- Added live shaderless MilkDrop transitions between two running presets, with
  a snapshot fallback when extra state cannot be allocated.
- Improved desktop formula compatibility for Hexcollie and Clouded Bottle presets.
- Reduced formula dispatch, renderer state copying, geometry submission and
  transition overhead without intentionally simplifying preset behavior.
- Refined ship collision clearance; added wall recoil, blinking recovery,
  double-L/R barrel rolls and gradual ship materialization.
- Added four music-reactive exhaust lights with dynamic brightness and color.
- Corrected Monkey title rendering, fitted LCD/TV screen boundaries and improved
  translated text layout.
- Added an optional always-visible StreamerOC overlay (`overlay_always=1`).

### Upgrade notes

- Update the server and both PSP files (`EBOOT.PBP` and `PSPStreamer.prx`) together
  when upgrading from 1.8. Keep the existing persistent server volume and PSP state.
- The latest 0.1.61 cover-view update is web-only; the 0.1.60 PSP build remains current.
- Newly delivered features have been confirmed working by the user. Enemies,
  wall damage and a health bar remain deferred and are not part of this release.
