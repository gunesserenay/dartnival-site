# dartnival-site

The web pages of **Dartnival: Dart Roguelite**, served by GitHub Pages at
https://gunesserenay.github.io/dartnival-site/

- `index.html`: the game's page; the store buttons become links at launch (see the comment in the file).
- `privacy.html`, `support.html`, `terms.html`: in English and Turkish. The game's Settings and Golden
  Invitation pages link to them, and so do the store listings.
- `assets/`: styles, the app icon, art from the game (`assets/art`), and the Bungee font (SIL Open Font
  License, `assets/fonts/Bungee-OFL.txt`).

The app-ads.txt file for AdMob lives at the root of the domain, in the `gunesserenay.github.io` repository.
- `tools/board_svg.py`: draws the home page's dartboard (the game's edgeless board) as SVG from the game's
  board numbers; paste its output over the `<svg class="feature-art board">` in `index.html`.
