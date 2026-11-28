"""Erzeugt die Pixel-SVGs (Bodensee-Landschaft, Karten-Icons) als Inline-Snippets."""
import math, sys, pathlib

out = pathlib.Path(sys.argv[1])
W, H, LAKE = 160, 44, 33


def cols_path(heights, top_limit=LAKE, step=1):
    d = []
    for x, y in enumerate(heights):
        if y < top_limit:
            d.append(f"M{x} {y}h1v{top_limit - y}h-1z")
    return "".join(d)


def merge_rows(cells):
    """cells: set of (x,y) -> path with horizontal runs."""
    d, rows = [], {}
    for x, y in cells:
        rows.setdefault(y, []).append(x)
    for y, xs in sorted(rows.items()):
        xs.sort()
        start = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == prev + 1:
                prev = x
                continue
            d.append(f"M{start} {y}h{prev - start + 1}v1h-{prev - start + 1}z")
            if x is not None:
                start = prev = x
    return "".join(d)


# Berge: Alpen hinten, Hügel vorne (stufig, alle 2 px ein Schritt)
def mountains(peaks, base):
    hs = []
    for x in range(W):
        h = base
        for px, py, slope in peaks:
            h = min(h, py + abs(x - px) * slope)
        hs.append(int(round(h / 1)))
    # in 2er-Blöcke quantisieren -> Pixel-Look
    return [hs[x - x % 2] for x in range(W)]

back = mountains([(18, 12, 0.9), (44, 8, 0.8), (70, 14, 0.9), (104, 10, 0.75), (134, 13, 0.85), (158, 16, 0.9)], LAKE)
front = mountains([(8, 24, 0.5), (40, 26, 0.45), (88, 25, 0.5), (126, 23, 0.4), (154, 27, 0.5)], LAKE)
snow = set()
for x, y in enumerate(back):
    if y < 17:
        for yy in range(y, min(y + 2 + (17 - y) // 4, LAKE)):
            snow.add((x, yy))

# Sonne/Mond
sun = set()
cx, cy, r = 128, 7, 4.6
for y in range(int(cy - r) - 1, int(cy + r) + 2):
    for x in range(int(cx - r) - 1, int(cx + r) + 2):
        if (x - cx + .5) ** 2 + (y - cy + .5) ** 2 <= r * r:
            sun.add((x, y))

# Wellen auf dem See (deterministisch)
waves = set()
for i in range(40):
    x = (i * 37 + 11) % (W - 6)
    y = LAKE + 2 + (i * 7) % (H - LAKE - 3)
    for k in range((i % 3) + 2):
        waves.add((x + k, y))

# Sterne und Wolken
stars = {((i * 53 + 7) % W, (i * 29 + 3) % 14) for i in range(26)}
stars = {(x, y) for x, y in stars if not (118 < x < 138 and y < 13)}
clouds = set()
for ox, oy in [(22, 4), (76, 7), (150, 3)]:
    for x in range(ox, ox + 12):
        clouds.add((x % W, oy + 1))
    for x in range(ox + 3, ox + 8):
        clouds.add((x % W, oy))

# Segelboot
boat = {(x, 38) for x in range(60, 69)} | {(x, 39) for x in range(61, 68)}
sail = set()
for y in range(30, 38):
    for x in range(64, 64 + (y - 29) // 2 + 1):
        sail.add((x, y))
mast = {(63, y) for y in range(29, 38)}

landscape = f'''<svg class="scene" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" shape-rendering="crispEdges" aria-hidden="true">
  <rect class="sc-sky" width="{W}" height="{LAKE}"/>
  <path class="sc-stars" d="{merge_rows(stars)}"/>
  <path class="sc-clouds" d="{merge_rows(clouds)}"/>
  <path class="sc-sun" d="{merge_rows(sun)}"/>
  <path class="sc-back" d="{cols_path(back)}"/>
  <path class="sc-snow" d="{merge_rows(snow)}"/>
  <path class="sc-front" d="{cols_path(front)}"/>
  <rect class="sc-lake" y="{LAKE}" width="{W}" height="{H - LAKE}"/>
  <path class="sc-wave" d="{merge_rows(waves)}"/>
  <path class="sc-mast" d="{merge_rows(mast | boat)}"/>
  <path class="sc-sail" d="{merge_rows(sail)}"/>
</svg>'''


def icon(rows, name):
    main, acc = set(), set()
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            (main if c == "#" else acc if c == "+" else set()).add((x, y))
    w = max(len(r) for r in rows)
    return (f'<svg class="px-icon" viewBox="0 0 {w} {len(rows)}" shape-rendering="crispEdges" aria-hidden="true">'
            f'<path class="i-main" d="{merge_rows(main)}"/><path class="i-acc" d="{merge_rows(acc)}"/></svg>')


people = [
    "...####......",
    "..######.+++.",
    "..######+++++",
    "...####.+++++",
    ".........+++.",
    ".########....",
    "##########+++",
    "##########+++",
    "##########+++",
]
controller = [
    "..##########..",
    ".############.",
    "###.######+###",
    "##...####+.+##",
    "###.######+###",
    "##############",
    "####......####",
    ".##........##.",
]
heart = [".++.++.", "+++++++", "+++++++", ".+++++.", "..+++..", "...+..."]
bubble = []
for y in range(9):
    row = ["#"] * 14
    if y in (0, 8):
        row[0] = row[13] = "."
    hy = y - 1
    if 0 <= hy < len(heart):
        for i, c in enumerate(heart[hy]):
            if c == "+":
                row[3 + i] = "+"
    bubble.append("".join(row))
bubble += ["..##..........", "..#..........."]

out.joinpath("scene.svg.txt").write_text(landscape)
out.joinpath("icon-people.txt").write_text(icon(people, "people"))
out.joinpath("icon-controller.txt").write_text(icon(controller, "controller"))
out.joinpath("icon-bubble.txt").write_text(icon(bubble, "bubble"))
print("ok", len(landscape))
