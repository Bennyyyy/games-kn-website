# Website – gamesKN

Website der Community gamesKN (Spieleentwicklung in Konstanz und Umgebung) unter https://games-kn.de. Statisches HTML/CSS ohne Build-Schritt, ohne JavaScript, ohne externe Abhängigkeiten (Systemschriften, keine Cookies, kein Tracking).

Hintergrund (Plattformen, Domain, Hosting, Ausrichtung) steht in der Wissensbasis `/workspaces/work/games-kn` (`10-community/platforms.md`).

## Struktur

- `index.html` – One-Pager: Hero mit Discord-Link, Was wir machen, Demnächst (Events), Mach mit
- `impressum.html`, `datenschutz.html` – Pflichtseiten (noindex)
- `big-cheese-privacy.html` – Weiterleitung auf https://krauthead.de/big-cheese/privacy.html (seit 10.12.2026; die Datenschutzerklärung von Big Cheese liegt jetzt auf der Krauthead-Website, ältere Builds und Links zeigen noch hierher)
- `style.css` – gesamtes Styling (Rubik + Pixel-Akzente; Nacht/Tag am See nach Systemeinstellung, Animationen respektieren prefers-reduced-motion)
- `favicon.svg` – Logo A als quadratisches Icon
- `assets/` – Logo A als SVG (dunkel/hell, breit und quadratisch), `logo-a-inline.svg.txt` (Header-Fassung mit CSS-Variablen), `discord-icon-512.png` (Discord-Server-Icon)
- `fonts/` – Rubik (Überschriften, Buttons) und Pixelify Sans (nur kleine Labels), beide SIL OFL 1.1 und selbst gehostet; Fließtext in Systemschrift
- `tools/gen_logo.py` – erzeugt Logo A und die Icon-Fassungen als SVG-Pfade aus Rubik (braucht fontTools und die .woff-Dateien von @fontsource/rubik)
- `drafts/` – Entwürfe, nicht versioniert (z. B. `drafts/logos.html` zum Vergleich der Logo-Varianten)
- `tools/gen_svg.py` – erzeugt die Pixel-Grafiken (Bodensee-Szene, Karten-Icons), die inline in `index.html` stehen: `python3 tools/gen_svg.py <zielordner>`
- `CNAME` – Custom Domain für GitHub Pages

## Lokal ansehen

```sh
python3 -m http.server 8000
# http://localhost:8000
```

## Hosting

GitHub Pages (Branch `main`, Root), Custom Domain `games-kn.de`, DNS bei Strato.

## Ausbaustufen

- Projekte der Mitglieder ausstellen (Karten mit Bild + Link zu itch.io o. Ä.)
- Events-Liste pflegen (vergangene Events als Archiv)
