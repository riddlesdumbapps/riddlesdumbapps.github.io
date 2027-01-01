# This site has moved to https://t9tools.github.io

Its source is now in https://github.com/t9tools/t9tools.github.io (folder `source/`). Change it there.

This repository stays so that old links keep working: every page in `docs/` forwards to the same page at the new address, and the pictures and `T9Tools.apk` are still served. Don't run `build.py` here, because it would replace the forwards. `forward.py` made them.

The notes below are from before the move.

# T9Tools website

- `docs/` is the finished site. GitHub Pages serves it (Settings, Pages, branch main, folder /docs). Any plain web host works too.
- `docs/static/config.js` (made from `static/config.js`) holds the links: Buy Me a Coffee, forum, starter kit, Pigeon, source zips. An empty link shows "coming soon".
- `preview/` is the same site in one page, only for showing it privately as an artifact.

## Change something
Words: `content.py` (apps) and `build.py` (home, install, Launchpad, support, licences). Pictures: `screens/<name>.png`, 480x854; replace the file, keep the name. New app version: also change `ver` in `content.py`. Then `python3 build.py` (needs Pillow).

Pictures of Weigh-In, To-Do, Nutrition Buddy, Pocketbook and Sidekick come from each app's `desktop/Shots.java` with the size set to 480x854 and made-up shop and town names. No real names, towns or numbers in pictures.

## Keypad version
`t9/` is for the phone's own browser: one column, big text, plain links. Arrows move the highlight and OK opens. There are no number key shortcuts. `detect.js` (put in every page) sends an XP3+ there: by the model X320 in the browser's name, by asking the browser for the model, or because it is a small Android phone without touch. `?full=1` keeps the full site and is remembered; the footer's Keypad version link clears that.

## The Install T9Tools button (get.html)
`static/usb.js` talks to the phone over USB from Chrome or Edge. Its source is `usb/index.js`. To rebuild it: `cd usb`, `npm ci`, `npm run build`.
The app it installs is `apk/T9Tools.apk`. To release a new T9Tools, replace that file and run `python3 build.py`, which also updates the checksum in the page.

## Before going public
- Licences: every app is GPL-3.0 except Pigeon (AGPL-3.0). Their source is linked on the licences page; keep those links working.
- Pigeon stops sending about 90 days after its Signal version; the site says so.
- Never upload signing keys.

The home page phone: markup in `phone()` in `build.py`, what each key does in `static/site.js`, the drawing in `static/site.css`. Its shape follows Sonim's own pictures of the XP3plus 5G; no Sonim logo or picture is used.

The Tapedeck page has moving pictures: `films/` holds recordings of the real app (MP4 and WebM), named in `FILMS` in `build.py`. Each starts and ends on the picture it covers, so replace both together. How to record new ones: `picture-tools/tapedeck-film/` in the project files.
