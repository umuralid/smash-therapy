# Stillroom 3D v2 — tactile playground

Standalone browser game; no build step, backend, paid API, external model or audio download. Deploy all five runtime files (`index.html`, `manifest.webmanifest`, `sw.js`, `icon-192.png`, `icon-512.png`) together in the root of the public GitHub repository `umuralid/smash-therapy`. The existing v1 game is upgraded in place; do not delete its repository history. The optional README and tests can also be uploaded.

## Play locally
Open `index.html` in Chrome or another current browser for the core game. For local PWA testing, serve this folder using `python3 -m http.server 8000` and visit `http://localhost:8000/`. The hosted HTTPS version is needed for normal app installation. No sign-in required.

## Modes
- Tactile studio: all unlocked materials, including the original 12.
- Rage room: five breakable stations, first-person camera, WASD movement, touch directional buttons. Orbit/Shift-drag/right-drag to look; aim at a station and tap or press Space. Next target moves to the next station. Reset renews the current object. The room is a bounded simulation, not a fully destructible building.
- Hydraulic press: hold or tap Crush; the ram descends as the object is damaged.
- Cutting studio: layered soap, sand, foam and chalk, with slice animation and debris.
- Ragdoll lab: stylized robots and training dummies with articulated wobble; non-graphic, no full joint constraint solver.
- Vehicle bay: miniature cars and related variants, dent-like scaling, rotations and debris. Not a realistic vehicle deformation or crash solver.
- Relax room: bubble popping, soft textures, slime and foam.

134 catalogue entries, including the original 12. These are shared procedural mesh families with model, color and size variations, NOT 134 individually sculpted photorealistic assets. 68 entries start unlocked; clear objects for XP to unlock the rest. Six achievements and XP are stored on the device. Original counters, four interaction modes, orbit/zoom, slow motion, haptics, auto refill, optional ambience and consent-based analytics are retained. Reset session resets interaction counters, not lifetime achievements. Low/Auto/High performance settings control render resolution and debris budget. Debris uses substeps, gravity, friction, bounce, approximate pairwise sphere contacts (bounded subset; disabled in battery saver), and room wall bounds. Lighting is procedural, not physically accurate ray tracing. WebGL and software 3D paths are included; only the software path was exercised in the delivery browser.

## Recording and sharing
Click Record clip to capture the 3D canvas and generated game audio, not microphone or camera. Stop to preview, download WebM/MP4 depending on browser, or use native file sharing where available. The limit is 60 seconds; clips remain local unless the user explicitly shares or downloads them. Chrome desktop is recommended. Other browsers may not support MediaRecorder/canvas capture. The clean view hides the scene overlay. The audio is synthesized and layered with stereo panning, material resonance, debris impacts, bass/treble controls, limiter and optional ambient noise; no studio recordings or externally licensed assets are bundled.

## Visitor analytics (optional, free GA4 standard)
Create a Google Analytics web data stream for `https://umuralid.github.io/smash-therapy/`. Set `const GA_ID = '';` inside index.html to your public `G-...` measurement ID. If you previously configured a measurement ID in v1, copy that same value into v2 before uploading. Do not insert passwords, secret keys, or service credentials. Analytics is disabled until the ID is configured AND a visitor explicitly allows analytics. Revocation is available via Privacy. The game never requires tracking; ad personalization/signals are disabled. Events: `game_start`, `object_complete`, `material_select`, `game_mode_select`, `clip_created` (event params include game_mode, material, interaction as applicable). Register applicable event parameters as GA4 event-scoped custom dimensions to report on them. GA4 metrics are estimates and do not include all users who decline or block tracking; engagement time is not an exact gameplay timer. Actual collection needs verification in Realtime/DebugView after deployment. No tracking of video contents or microphone/camera.

## Publish via GitHub Pages
1. Clone the existing repo (or use the existing local checkout): `git clone https://github.com/umuralid/smash-therapy.git`.
2. Copy the five runtime files to the repository root, replacing older copies; optionally add README and tests. Keep your GA ID if configured.
3. `git add index.html manifest.webmanifest sw.js icon-192.png icon-512.png README.md tests` (omit optional paths if not copied).
4. `git commit -m "Upgrade Stillroom to v2"` then `git push origin main`.
5. In Settings → Pages use Deploy from a branch / main / root. No GitHub Actions workflow edits or PAT workflow scope needed. Check Actions for green deployment and visit https://umuralid.github.io/smash-therapy/ . If old version is cached, hard refresh. The v2 service worker replaces its old cache after successful activation.

Install on iPhone: Safari Share → Add to Home Screen. Android/desktop: browser Install app if supported. Once hosted and the service worker has cached all runtime files, supported play should work offline. Hosted installation and offline reload still need verification.

## Tests and coverage
`pip install playwright` and ensure Chromium is installed at `/usr/bin/chromium` (or adapt executable path). Run `python tests/browser.py` and `python tests/pwa.py`. Browser script tests all seven modes, all 134 catalogue geometry builds, XP and movement, recording, audio and mobile overflow. `node --check` on the inline JavaScript passed. The browser tests passed using in-page content and software 3D rendering. PWA test could not run in delivery environment because localhost navigation was blocked by administrator policy; it is included for local or CI verification. GPU WebGL, Safari/iPhone, actual GA collection, native sharing, hosted install and performance on real mobile hardware were not verified.

No mandatory paid dependencies. GitHub Pages and standard GA4 are subject to provider terms and usage limits. The app's geometry, UI and sound synthesis are original procedural code; no third-party models or recordings are required. This is a stylized upgrade, not an AAA photorealistic destruction simulator.
