# dartnival-site

The web pages of **Dartnival: Dart Roguelite**, served by GitHub Pages at
https://gunesserenay.github.io/dartnival-site/

- `index.html`: the game's page; the App Store and Google Play buttons are links (see the comment in the file
  for what changes at the global launch).
- `get/`: the one link every share from the game carries; it sends an iPhone to the App Store, an Android phone
  to Google Play and anything else to the home page. Both stores are open; `ON_APP_STORE` and
  `ON_GOOGLE_PLAY` in `get/index.html` turn one off (its phones then go to the home page).
- `privacy.html`, `support.html`, `terms.html`: in English and Turkish. The game's Settings and Golden
  Invitation pages link to them, and so do the store listings.
- `assets/`: styles, the app icon, art from the game (`assets/art`), and the Bungee font (SIL Open Font
  License, `assets/fonts/Bungee-OFL.txt`).

The app-ads.txt file for AdMob lives at the root of the domain, in the `gunesserenay.github.io` repository.
- `tools/board_svg.py`: draws the home page's dartboard (the game's edgeless board) as SVG from the game's
  board numbers; paste its output over the `<svg class="feature-art board">` in `index.html`.
