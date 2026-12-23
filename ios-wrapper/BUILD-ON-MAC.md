# Soarcast iPhone app: build steps for a Mac with Xcode

This folder is a Capacitor 9 iOS wrapper. The Soarcast web app (index.html, manifest,
icons) is copied into the app bundle, so the app opens without loading GitHub Pages
and works offline. Live forecasts still need a connection; the last saved forecast
for each site is shown when offline.

Already done on the Linux box:
- Capacitor project created (`npm install`, `npx cap add ios`).
- iOS app icon (1024x1024, no transparency) and splash screens generated from the
  existing Soarcast icons, in `ios/App/App/Assets.xcassets/`.
- Bundle identifier `org.actionobject.soarcast`, display name Soarcast, version 1.0,
  minimum iOS 16, dark background #0a111b.
- The Capacitor SPM symlink at `ios/App/CapApp-SPM/symlinks/capacitor-ios` is
  gitignored. GitHub Pages cannot archive that broken checkout symlink.
  `npm install` recreates it via `scripts/link-capacitor.mjs`.

Still needed (requires macOS + Xcode, an Apple Developer account, and signing):

1. Install Xcode from the Mac App Store and open it once to finish setup.
2. Install Node.js (https://nodejs.org) if `node -v` fails.
3. Get this folder onto the Mac (for example `git clone https://github.com/actionobject/soarcast.git`),
   then:
   ```
   cd soarcast/ios-wrapper
   npm install
   npm run sync:web
   npx cap sync ios
   node scripts/link-capacitor.mjs
   npx cap open ios
   ```
4. In Xcode, select the **App** target > **Signing & Capabilities**, tick
   "Automatically manage signing", and choose Brian's Apple Developer team.
   Change the bundle identifier if `org.actionobject.soarcast` is not available.
5. Run on the iPhone simulator or a connected iPhone to check it opens offline
   (turn on Airplane Mode after one online launch).
6. To submit: **Product > Archive**, then in the Organizer choose
   **Distribute App > App Store Connect > Upload**.
7. In App Store Connect, create the app record, fill in the listing from
   `app-store-listing.md`, add screenshots, and submit for review.

Whenever Soarcast changes, rerun `npm run sync:web && npx cap sync ios && node scripts/link-capacitor.mjs` before building.
