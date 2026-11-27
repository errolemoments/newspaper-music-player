# The Newspaper Music Player

The Newspaper ("water song") is a Metro-style music player for your own music: local files and your Plex server. Runs on Mac, Windows and Android from one codebase (`www/index.html`).

## Android phones with Advanced Protection (or any phone): install the web app
Open **https://errolemoments.github.io/newspaper-music-player/** in Chrome, then tap **Install** on the blue bar (or Chrome menu → **Add to Home screen**). It opens full screen with the The Newspaper icon and updates itself every time it opens. Plex connects over its secure (https) connection.

## Get the installers (no coding tools needed on your computer)

1. Create a new **private** repository on GitHub and upload everything in this folder.
2. Open the repo's **Actions** tab → **Build The Newspaper** → **Run workflow**.
3. When it finishes (about 10 minutes), open the run and download:
   - `ThuyCa-macOS` → `.dmg` for Apple silicon (arm64) and Intel (x64)
   - `ThuyCa-Windows` → `.exe` installer
   - `ThuyCa-Android` → `ThuyCa.apk`
4. Every push to main also publishes a GitHub Release (named after the version in package.json) with all three attached.

### First launch
- **Mac:** the app isn't code-signed, so right-click it → **Open** → **Open**, or allow it in System Settings → Privacy & Security.
- **Windows:** SmartScreen will warn about an unknown publisher → **More info** → **Run anyway**.
- **Android:** open the APK on your phone and allow "install unknown apps" for your browser or file manager.

## Updates
- **Windows** downloads new versions in the background and asks you to restart.
- **Mac and Android** check GitHub every few hours (or Sources → Check for updates) and show a bar with a Download button. On Android, open the downloaded APK and it installs over the old one, keeping your data.
- To publish an update: raise `version` in package.json (e.g. 1.0.1) and push to main. The workflow builds everything and creates the release the apps look for.
- The repo must be **public** for the apps to see releases without a password. Nothing secret is in the code; your Plex sign-in stays on each device.

## Sync between Mac, PC and Android
Sources → **Sign in with Google** in the web app on each device, once. You stay signed in (Firebase Authentication), and data syncs live through a private Firestore document only your account can read. On a Mac or PC, install the web app from Chrome or Edge and sign in there.
Loves, liner notes, pins, listening history, play counts and accent colour sync through your Google account. The newest change wins, and play counts add up across devices. Plex loves (as 5-star ratings) and plays also sync through your Plex server.

## Android signing
`build/android-debug.keystore` signs every APK with the same key, so updates install over the old version. Anyone with this repo could sign an app as The Newspaper, which only matters if you install an APK from somewhere other than your own Releases page.

## Build on your own machine instead
```bash
npm install
npm start                # run the desktop app
npm run dist:mac         # on a Mac → dist/*.dmg
npm run dist:win         # on Windows → dist/*.exe
npm run android:init     # once (needs Android Studio + JDK 21)
npm run android:apk      # → android/app/build/outputs/apk/debug/app-debug.apk
```
After editing `www/index.html`, run `npx cap sync android` before rebuilding Android.

## Plex
Sources → **Sign in with Plex** opens Plex's own sign-in page; approve "The Newspaper" and pick your server. The Newspaper tries the local connection first, then remote, then Plex relay. Songs stream with direct play, and a song is marked played on your server once you've heard 90% of it.
You can also connect manually with your server address (e.g. `http://192.168.1.20:32400`) and an X-Plex-Token.

## What's inside
- **Quickplay:** Metro live tiles (now playing flips to show the song), plus recent, pinned and newly added albums
- **Collection:** artists by album artist (compilations stay together), albums in release order, songs in disc and track order. Search ranks songs, artists and albums, ignores accents and handles typos
- **Music facts:** a "From the archives" box on the front page and under Up Next (no pop-ups; turn off in Sources)
- **On this day in music:** tap any story to read it inside the app, laid out like an article; what happened, who was born and who we remember in music history today (Wikipedia "On this day" feed), also on the front page
- **Radio:** AM and FM stations by state with a tuning dial, saved stations and worldwide search (Radio Browser directory)
- **The Charts:** free, legal music posted by the artists themselves on Audius. Trending songs this week, this month, all time or rising, by genre; search any artist or song; plays nonstop, carrying on with similar music when a list ends. Search also finds free live concerts the band allows (Internet Archive Live Music Archive). Plus curated ad-free stations (SomaFM)
- **First-run tour:** a short guided tour of each section (replay it from Sources)
- **Podcasts:** search every show and episode (Apple Podcasts directory), follow shows, resume where you left off, −15/+30 and playback speed
- **Styles:** four newspaper styles: Broadsheet (default), Magazine, Tabloid and Market Edition, Meta Modern (default: cream poster, marbled planets, arched frame), Meta Night, Metro, Minimal (paper white), Retro Hi-Fi, Arcade (8-bit) and Futurism, in sources
- **Now playing:** giant drifting artist name, visualizer, accent colour taken from the album art, a squircle touch pad (swipe = skip, slide up/down = volume, tap = play/pause, hold = love)
- **Smart DJ:** learns which artists you play back to back, favours loved songs, brings back songs you haven't heard lately, and keeps the queue topped up
- **Soundtrack fitter:** give it a length (e.g. 4:30 slideshow) and it builds a set that ends on time
- **Liner notes:** attach a story to any song; it appears whenever that song plays
- **Rewind:** top songs and artists, minutes listened, and "on this day"
- **Session timer:** 25-minute focus session or fade-out after 15/45/60 min
- Lock-screen and media-key controls; keyboard: Space, ←/→ seek, Shift+←/→ skip, ↑/↓ volume, L love, N note, 1–7 switch sections
- **Backup:** copy your loves, notes and history and paste them on another device

## Ideas for version 2
- Background playback on Android with the screen off (add a native media-session plugin)
- Remember local folders between launches on desktop (File System Access handles)
- Party mode: guests add songs to the queue from their phones through a QR code
- Export the fitter's set and photos together as a finished slideshow video

## Accessibility
- Skip-to-content link, a real page heading, labelled sections and the current section announced
- Every song, station and episode row works with the keyboard (Tab, then Enter or Space) and is labelled for screen readers
- Visible focus outlines, 44px touch targets, reduced-motion support, and status messages announced politely
- The front page stacks into columns on any screen size, and the masthead folds away as you scroll on phones

## How-to guide

[The Newspaper Music Player: How-To Guide (PDF)](docs/The-Newspaper-Music-Player-How-To-Guide.pdf), also linked from the About page in the app.

## About

The app has an **About** page with what's in each edition, privacy, credits and the version.

Made by the editor, **ERROLE** · [errole.com](https://errole.com)
