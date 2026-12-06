# Stillroom 3D — Tactile ASMR studio

A standalone, free-to-host 3D browser sandbox with 12 procedural materials: crystal, ceramic, layered soap, kinetic sand, bubble wrap, slime, wood, chalk, ice, metal can, foam training dummy and foam blocks. No dependency downloads, paid services, sign-in, microphone or camera needed for play.

## Play
Open `index.html` in a current desktop or mobile browser. Tap or drag over the object, or click Interact / press Space. Select tap, slice, crush (hold to repeat), or soft touch; each changes the interaction intensity. Bubble wrap has 24 separate poppable cells. Switch on Orbit and drag to rotate the camera, or use right mouse drag; zoom using the buttons or mouse wheel. Start with a low audio volume. Optional slow motion, quiet ambience, haptics and automatic refill are available. Your local interaction/completion counters are stored on your device.

## Rendering and physics
The application builds actual 3D mesh geometry, model/view/projection transforms, perspective camera and directional/specular lighting. It attempts WebGL first and falls back to a software 3D triangle renderer with depth sorting. The fragments move, rotate, fall and bounce on a virtual ground plane. Material shapes, chips and sounds are procedural and stylized; this is not photorealistic glass refraction, physically exact cutting, a full rigid-body collision solver, or a soft-body simulation. The foam dummy is non-graphic. Sounds are synthesized using Web Audio API and stereo panning, not real studio recordings or measured binaural/HRTF samples. Visual frame rate and haptic support depend on device/browser.

## Deploy for free
1. Create a new public GitHub repository `smash-therapy` (do not overwrite CricketKit).
2. Extract the ZIP. Upload `index.html`, `manifest.webmanifest`, `sw.js`, and both PNG icons to the repository root. README and tests are optional.
3. Settings → Pages → Deploy from a branch → main → / (root) → Save. No GitHub workflow file, token workflow permission or build step required.
4. Once the deployment succeeds, visit `https://umuralid.github.io/smash-therapy/` if using that repository name and account.
5. Optional installation: on iPhone, Safari → Share → Add to Home Screen; on Android, Chrome menu → Install app/Add to Home Screen (availability depends on browser). The manifest and network-first offline cache are included. Service worker needs HTTPS or localhost and a successful initial online load. PWA installation/offline behavior has not been verified on a deployed site.

## Owner analytics — optional, free GA4
1. At https://analytics.google.com/ create a Google Analytics 4 property and web stream for your actual hosted game URL.
2. In `index.html`, set `const GA_ID = '';` to your public web Measurement ID, e.g. `const GA_ID = 'G-XXXXXXXXXX';` (replace example with your ID).
3. Commit the change and let Pages redeploy. Visit the game, allow analytics, and interact. Check Reports → Realtime in GA4.
4. Track total/active users, sessions, engagement, approximate country and device breakdown, and custom events `game_start`, `material_select`, `object_complete`. Register `material` and `interaction` as event-scoped custom dimensions if needed.

Analytics is opt-in, starts only with a configured ID on an HTTP(S) copy, and can be disabled at any time via Privacy. Advertising storage/signals and personalization are disabled. Game counters are not global visitor numbers. Analytics estimates unique users and misses visitors who decline, block tracking or play offline; active users are not exact concurrent players. No real data is collected yet. Review applicable privacy laws and publish an appropriate notice before launch.

## Tests and limitations
JavaScript syntax validated; Chromium in-page rendering (direct navigation blocked by environment) verified software-rendered 3D, completion of all 12 materials, orbit drag, audio initialization, ambience toggle, privacy dialog and mobile viewport width. GPU WebGL initialization was blocked in the test environment; the hardware shader path, sound quality on headphones, actual mobile hardware performance, public hosting, PWA and GA4 receipt remain unverified. `tests/browser.py` requires Python Playwright and Chromium at `/usr/bin/chromium` (adjust for other platforms). Run from a writable directory; it writes screenshots. No paid services required; hosting and analytics are subject to provider limits.
