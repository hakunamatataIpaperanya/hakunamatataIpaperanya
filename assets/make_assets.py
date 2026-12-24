#!/usr/bin/env python3
"""Draw the kawaii pixel art for the GitHub profile README.

Run:  python3 assets/make_assets.py      (writes the .svg files next to this script)

Everything is drawn from code, with no external images or fonts, so GitHub renders it as-is.
Wide pictures are 840 px and the README shows them 1:1, so every pixel stays square and sharp.
The *_night twins follow the GitHub theme: by day the cats have a picnic, by night they are asleep.
The mascots are original characters: Mochi (blue), Yume (lavender), Mikan (orange) and Dino (mint).
make_avatar.py imports the jelly-cat mascot from here.
"""
import math
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
W = 840                      # width of every wide picture


def n(v):
    """A number, written as short as possible."""
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else f"{v:.3f}".rstrip("0").rstrip(".")
    return str(v)


# ------------------------------------------------------------------ pixel font
_U = {
    'A': ".###. #...# #...# ##### #...# #...# #...#",
    'B': "####. #...# #...# ####. #...# #...# ####.",
    'C': ".###. #...# #.... #.... #.... #...# .###.",
    'D': "####. #...# #...# #...# #...# #...# ####.",
    'E': "##### #.... #.... ####. #.... #.... #####",
    'F': "##### #.... #.... ####. #.... #.... #....",
    'G': ".###. #...# #.... #.### #...# #...# .####",
    'H': "#...# #...# #...# ##### #...# #...# #...#",
    'I': ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    'J': "..### ...#. ...#. ...#. #..#. #..#. .##..",
    'K': "#...# #..#. #.#.. ##... #.#.. #..#. #...#",
    'L': "#.... #.... #.... #.... #.... #.... #####",
    'M': "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    'N': "#...# #...# ##..# #.#.# #..## #...# #...#",
    'O': ".###. #...# #...# #...# #...# #...# .###.",
    'P': "####. #...# #...# ####. #.... #.... #....",
    'Q': ".###. #...# #...# #...# #.#.# #..#. .##.#",
    'R': "####. #...# #...# ####. #.#.. #..#. #...#",
    'S': ".#### #.... #.... .###. ....# ....# ####.",
    'T': "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    'U': "#...# #...# #...# #...# #...# #...# .###.",
    'V': "#...# #...# #...# #...# #...# .#.#. ..#..",
    'W': "#...# #...# #...# #.#.# #.#.# #.#.# .#.#.",
    'X': "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    'Y': "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..",
    'Z': "##### ....# ...#. ..#.. .#... #.... #####",
    '0': ".###. #...# #..## #.#.# ##..# #...# .###.",
    '1': "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.",
    '2': ".###. #...# ....# ...#. ..#.. .#... #####",
    '3': "##### ...#. ..#.. ...#. ....# #...# .###.",
    '4': "...#. ..##. .#.#. #..#. ##### ...#. ...#.",
    '5': "##### #.... ####. ....# ....# #...# .###.",
    '6': "..##. .#... #.... ####. #...# #...# .###.",
    '7': "##### ....# ...#. ..#.. .#... .#... .#...",
    '8': ".###. #...# #...# .###. #...# #...# .###.",
    '9': ".###. #...# #...# .#### ....# ...#. .##..",
    ' ': "..... ..... ..... ..... ..... ..... .....",
    '.': "..... ..... ..... ..... ..... .##.. .##..",
    ',': "..... ..... ..... ..... .##.. .##.. .#...",
    '!': "..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..",
    '?': ".###. #...# ....# ...#. ..#.. ..... ..#..",
    '-': "..... ..... ..... .###. ..... ..... .....",
    '+': "..... ..#.. ..#.. ##### ..#.. ..#.. .....",
    '=': "..... ..... ##### ..... ##### ..... .....",
    ':': "..... .##.. .##.. ..... .##.. .##.. .....",
    '/': "....# ....# ...#. ..#.. .#... #.... #....",
    '_': "..... ..... ..... ..... ..... ..... #####",
    '$': "..#.. .#### #.#.. .###. ..#.# ####. ..#..",
    '>': ".#... ..#.. ...#. ....# ...#. ..#.. .#...",
    '<': "...#. ..#.. .#... #.... .#... ..#.. ...#.",
    '(': "...#. ..#.. .#... .#... .#... ..#.. ...#.",
    ')': ".#... ..#.. ...#. ...#. ...#. ..#.. .#...",
    '~': "..... ..... .#... #.#.# ...#. ..... .....",
    '*': "..... #.#.# .###. ##### .###. #.#.# .....",
    '#': ".#.#. .#.#. ##### .#.#. ##### .#.#. .#.#.",
    "'": "..#.. ..#.. .#... ..... ..... ..... .....",
    '"': ".#.#. .#.#. ..... ..... ..... ..... .....",
    '·': "..... ..... ..#.. .###. ..#.. ..... .....",
    '♥': "..... .#.#. ##### ##### .###. ..#.. .....",
    '▶': "#.... ##... ###.. ####. ###.. ##... #....",
    '▼': "..... ..... ##### .###. ..#.. ..... .....",
    '[': ".###. .#... .#... .#... .#... .#... .###.",
    ']': ".###. ...#. ...#. ...#. ...#. ...#. .###.",
    '|': "..#.. ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
}
_L = {
    'a': "..... ..... .###. ....# .#### #...# .#### .....",
    'b': "#.... #.... ####. #...# #...# #...# ####. .....",
    'c': "..... ..... .###. #.... #.... #.... .###. .....",
    'd': "....# ....# .#### #...# #...# #...# .#### .....",
    'e': "..... ..... .###. #...# ##### #.... .###. .....",
    'f': "..##. .#... ####. .#... .#... .#... .#... .....",
    'g': "..... ..... .#### #...# #...# .#### ....# .###.",
    'h': "#.... #.... ####. #...# #...# #...# #...# .....",
    'i': "..#.. ..... .##.. ..#.. ..#.. ..#.. .###. .....",
    'j': "...#. ..... ..##. ...#. ...#. ...#. #..#. .##..",
    'k': "#.... #.... #..#. #.#.. ##... #.#.. #..#. .....",
    'l': ".##.. ..#.. ..#.. ..#.. ..#.. ..#.. .###. .....",
    'm': "..... ..... ##.#. #.#.# #.#.# #.#.# #...# .....",
    'n': "..... ..... ####. #...# #...# #...# #...# .....",
    'o': "..... ..... .###. #...# #...# #...# .###. .....",
    'p': "..... ..... ####. #...# #...# ####. #.... #....",
    'q': "..... ..... .#### #...# #...# .#### ....# ....#",
    'r': "..... ..... #.##. ##..# #.... #.... #.... .....",
    's': "..... ..... .#### #.... .###. ....# ####. .....",
    't': ".#... .#... ####. .#... .#... .#..# ..##. .....",
    'u': "..... ..... #...# #...# #...# #..## .##.# .....",
    'v': "..... ..... #...# #...# #...# .#.#. ..#.. .....",
    'w': "..... ..... #...# #...# #.#.# #.#.# .#.#. .....",
    'x': "..... ..... #...# .#.#. ..#.. .#.#. #...# .....",
    'y': "..... ..... #...# #...# #...# .#### ....# .###.",
    'z': "..... ..... ##### ...#. ..#.. .#... ##### .....",
}
_L.update({   # narrow letters hug their neighbours now that text is set proportionally
    'f': "..#.. .#... ###.. .#... .#... .#... .#... .....",
    'i': "#.... ..... #.... #.... #.... #.... #.... .....",
    'j': "..#.. ..... ..#.. ..#.. ..#.. ..#.. #.#.. .#...",
    'l': "#.... #.... #.... #.... #.... #.... .#... .....",
    't': ".#... .#... ###.. .#... .#... .#... ..#.. .....",
})
_U.update({
    'I': "###.. .#... .#... .#... .#... .#... ###..",
    '&': ".##.. #..#. #.#.. .#... #.#.# #..#. .##.#",
    '★': "..#.. ..#.. ##### .###. .#.#. #...# .....",
})
FONT = {k: v.split() for k, v in {**_U, **_L}.items()}


# ------------------------------------------------------------------ palette (kawaii pastel)
PL = "#4a3448"             # plum: outlines and text
INK = "#3a2838"            # eyes
PINK, PINK_L, PINK_D = "#ff8fb1", "#ffc6d6", "#e8678f"
MINT, MINT_L, MINT_D = "#a8e6c4", "#dcf7e8", "#6cc79b"
SKY_L, SKY_D = "#e3f3ff", "#7fb8e6"
LAV, LAV_L, LAV_D = "#cdbbff", "#efe9ff", "#a690ef"
BUT, BUT_L, BUT_D = "#ffe08a", "#fff4c7", "#e9b949"
PEACH, PEACH_D = "#ffcfb3", "#e8a07c"
BLUSH = "#ff9ab5"
WHITE = "#ffffff"

DAY = dict(
    night=False, ink=PL, edge=PL, accent="#dd5580", soft="#8a6a87", ear="#ffb7cd", halo=WHITE,
    sky=["#ffdbe7", "#ffe3ed", "#ffecf4", "#f6f0ff", "#ecf4ff", "#dff0ff"],
    far="#c8efd9", near="#a8e6c4", lip="#6cc79b", tuft="#82d3a8",
    letter=("#ff9dbd", "#ffc9da", "#ee7ba2"), outline="#5d3650", dot="#ff5f8d",
    typing="#fff3f7", page="#fff8f0", window="#f7fbff", wall=PINK_L, spot="#ffd6e2",
    slots=(("#ffdee8", PINK), (MINT_L, MINT_D), (SKY_L, SKY_D)), chips=(MINT_L, SKY_L, LAV_L, BUT_L))
NIGHT = dict(
    night=True, ink="#ffe9f3", edge="#c3b0f5", accent="#ff9dbd", soft="#b3a4dc", ear="#8d5f95", halo="",
    sky=["#2a2250", "#2f2758", "#352c61", "#3c316a", "#433673", "#4a3b7b"],
    far="#3b5a75", near="#3f7d6f", lip="#57a08c", tuft="#336a5e",
    letter=("#ffb7cf", "#ffdbe7", "#f08fb0"), outline="#1d1638", dot="#ff7fa6",
    typing="#2f2758", page="#2b2350", window="#272148", wall="#463d7f", spot="#554b94",
    slots=(("#553a63", "#b56f97"), ("#2f5563", "#5aa891"), ("#374a80", "#7396d6")),
    chips=("#34586b", "#3a5488", "#51438c", "#6a5474"))


# ------------------------------------------------------------------ drawing on a grid of cells
def rows_cells(rows, on="#"):
    return {(x, y) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == on}


def rows_cm(rows, pal, ox=0, oy=0):
    return {(x + ox, y + oy): pal[ch] for y, r in enumerate(rows) for x, ch in enumerate(r) if ch in pal}


def ell(cx, cy, rx, ry):
    return {(x, y) for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1)
            for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1)
            if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1}


def ring(cells, diagonal=False):
    """The one-cell outline around some cells."""
    near = [(1, 0), (-1, 0), (0, 1), (0, -1)] + ([(1, 1), (1, -1), (-1, 1), (-1, -1)] if diagonal else [])
    return {(x + dx, y + dy) for x, y in cells for dx, dy in near} - set(cells)


def tile(w, h):
    """A rectangle with pixel-rounded corners."""
    cut = {(x, y) for y, k in enumerate((3, 1, 1)) for x in range(k)}
    return {(x, y) for x in range(w) for y in range(h) if (min(x, w - 1 - x), min(y, h - 1 - y)) not in cut}


def cells_d(cells, fat=0):
    """(x, y) cells → path data, greedily merged into rectangles to keep the files small."""
    left, d = set(cells), []
    for x, y in sorted(left, key=lambda c: (c[1], c[0])):
        if (x, y) not in left:
            continue
        w = h = 1
        while (x + w, y) in left:
            w += 1
        while all((x + i, y + h) in left for i in range(w)):
            h += 1
        left -= {(x + i, y + j) for i in range(w) for j in range(h)}
        d.append(f"M{x} {y}h{n(w + fat)}v{h}h-{n(w + fat)}z")
    return "".join(d)


def paths(cm):
    """cm: {(x, y): colour} → one <path> per colour, in cell units."""
    layers = {}
    for c, col in cm.items():
        layers.setdefault(col, set()).add(c)
    return "".join(f'<path d="{cells_d(c)}" fill="{col}"/>' for col, c in layers.items())


def at(x, y, sc, inner):
    """Place something drawn in cell units: `sc` px per cell."""
    return f'<g transform="translate({n(x)} {n(y)})scale({n(sc)})">{inner}</g>'


def group(inner, cls, delay=0):
    """An animated group. `delay` is how many seconds into its loop it starts."""
    return f'<g class="{cls}" style="animation-delay:{n(-float(delay))}s">{inner}</g>'


def rect(x, y, w, h, fill):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"/>'


def svg(w, h, body, label, css="", still="", defs=""):
    """Motion only runs for people who have not asked for less of it. `still` styles the picture without motion."""
    css = "".join(rule for cls, rule in MOTION.items() if f'class="{cls}"' in body) + css
    still += ".ec{opacity:0}" if 'class="ec"' in body else ""
    style = f"<style>{still}@media(prefers-reduced-motion:no-preference){{{css}}}</style>" if css else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}"><title>{label}</title>{style}'
            f'{f"<defs>{defs}</defs>" if defs else ""}{body}</svg>\n')


MOTION = {   # shared animations: svg() adds the ones a picture uses
    "eo": ".eo{animation:eo 6s steps(1) infinite}@keyframes eo{93%{opacity:0}96%{opacity:1}}",
    "ec": ".ec{animation:ec 6s steps(1) infinite}@keyframes ec{93%{opacity:1}96%{opacity:0}}",
    "br": ".br{animation:br 2s steps(1) infinite}@keyframes br{50%{transform:translateY(1px)}}",
    "sl": ".sl{animation:br 4s steps(1) infinite}@keyframes br{50%{transform:translateY(1px)}}",
    "fl": ".fl{animation:fl 4s steps(1) infinite}@keyframes fl{80%{opacity:0}90%{opacity:1}}",
    "bl": ".bl{animation:bl 1.4s steps(1) infinite}@keyframes bl{50%{opacity:0}}",
}


# ------------------------------------------------------------------ text
def text_cells(s):
    """Cells of a line of pixel text (proportional, one cell between letters) and its width."""
    out, x = set(), 0
    for ch in s:
        cells = rows_cells(FONT[ch])
        if not cells:
            x += 4
            continue
        a, b = min(cx for cx, _ in cells), max(cx for cx, _ in cells)
        out |= {(x + cx - a, cy) for cx, cy in cells}
        x += b - a + 2
    return out, x - 1


def tw(s, sc):
    return text_cells(s)[1] * sc


def text(s, x, y, sc, fill, bold=False, halo=""):
    """`bold` widens every stroke by one pixel, `halo` draws a one-cell border around the letters.

    The edges are smooth, not snapped to the screen, so all words stay equally bold when a phone shrinks the picture.
    """
    d = cells_d(text_cells(s)[0], 1 / sc if bold else 0)
    back = f'<path d="{d}" fill="{halo}" stroke="{halo}" stroke-width="2"/>' if halo else ""
    return at(x, y, sc, f'{back}<path d="{d}" fill="{fill}" shape-rendering="geometricPrecision"/>')


def ctext(s, cx, y, sc, fill, bold=False, halo=""):
    return text(s, round(cx - tw(s, sc) / 2), y, sc, fill, bold, halo)


# ------------------------------------------------------------------ boxes
def ppath(x, y, w, h, s, offs):
    """Rectangle with stair-stepped (pixel-rounded) corners."""
    o, m = [*offs, 0], len(offs)
    left = [(x + o[m - i] * s, y + (m - j) * s) for i in range(m) for j in (i, i + 1)] + [(x + o[0] * s, y)]
    top = left + [(2 * x + w - a, b) for a, b in reversed(left)]
    return "M" + "L".join(f"{n(a)} {n(b)}" for a, b in top + [(a, 2 * y + h - b) for a, b in reversed(top)]) + "Z"


def card(x, y, w, h, fill, edge, s=3, offs=(2, 1)):
    """Pixel-rounded card: outline + inner fill."""
    return (f'<path d="{ppath(x, y, w, h, s, offs)}" fill="{edge}"/>'
            f'<path d="{ppath(x + s, y + s, w - 2 * s, h - 2 * s, s, offs)}" fill="{fill}"/>')


EAR = rows_cells(["....###......", "...#####.....", "..#######....", "..########...", ".##########..", ".###########."])
EAR_PINK = {(5, 1), *((x, 2) for x in (4, 5, 6)), *((x, 3) for x in (4, 5, 6, 7)), *((x, 4) for x in range(4, 9))}


def cat_box(h, fill, T):
    """A full-width box that is secretly a very flat cat. Its top edge is at 24 px, with two ears above it."""
    w, h = W // 4, h // 4 - 6
    body = {(x + 1, y + 7) for x, y in tile(w - 2, h - 2)}
    ears, pink = ({(x + 5, y + 1) for x, y in cells} for cells in (EAR, EAR_PINK))
    both = lambda cells: cells | {(w - 1 - x, y) for x, y in cells}
    shape = body | both(ears)
    cm = {**dict.fromkeys(ring(shape), T["edge"]), **dict.fromkeys(shape, fill), **dict.fromkeys(both(pink), T["ear"])}
    return at(0, 0, 4, paths(cm))


# ------------------------------------------------------------------ mascots (original characters)
# Jelly cats: a soft blob with pointy ears and a wavy bottom, a coloured outline,
# pastel shading with a glossy highlight, tiny upright eyes and pink whiskers.
MW, MH = 28, 21            # canvas grid
OX, OY = 3, 1              # body grid offset (room for the outline and whiskers)


def local(cells):
    """Body-grid coordinates → canvas coordinates."""
    return {(x + OX, y + OY) for x, y in cells}


JELLY = rows_cells(["...##..........##.....",
                    "..####........####....",
                    "..#####......#####....",
                    "..##################..",
                    *[".####################."] * 2,
                    *["######################"] * 8,     # soft bulge at the sides
                    *[".####################."] * 2,
                    "..##################..",
                    "..###..###..###..###.."])
INNER_EAR = {(3, 1), (4, 1), (4, 2), (18, 1), (17, 1), (17, 2)}
HILITE = {(3, 4), (4, 4), (3, 5)}
SHADE = {(x, y) for x, y in JELLY if y >= 15 or (x >= 19 and y >= 5)}
EYES_OPEN = {(7, 8), (7, 9), (14, 8), (14, 9)}
EYES_SHUT = {(6, 9), (7, 9), (8, 9), (13, 9), (14, 9), (15, 9)}
# small ω mouth drawn on a half-size pixel grid (half-cell units) so it stays tiny and centred
MOUTH_HALF = {(18, 21), (20, 21), (21, 21), (23, 21), (19, 22), (22, 22)}
CHEEKS = {(4, 10), (5, 10), (16, 10), (17, 10)}
WHISKERS = {(0, 10), (1, 10), (0, 12), (1, 12), (26, 10), (27, 10), (26, 12), (27, 12)}   # canvas coords
WHISKER_PINK = "#ff9ec4"


def compose(parts, edge=PL):
    """Paint parts in order, then wrap the union in a 1-pixel outline."""
    cm = {}
    for cells, col in parts:
        cm.update(dict.fromkeys(cells, col))
    mask = set(cm)
    cm.update(dict.fromkeys(ring(mask), edge))
    return cm, mask


def paint(cm, mask, cells, col):
    cm.update(dict.fromkeys(cells & mask, col))


def _yume(cm, mask):    # holographic pastel patches
    for (cx, cy, rx, ry), col in [((6.5, 6, 4, 2.8), "#ffd6ef"), ((15, 13, 5, 3.2), "#cfe5ff"),
                                  ((16, 5, 2.6, 1.8), "#d4f6e6"), ((5.5, 14, 3, 2), "#e2dbff")]:
        paint(cm, mask, ell(cx + OX, cy + OY, rx, ry), col)


def _mikan(cm, mask):   # soft tabby stripes
    paint(cm, mask, local({(10, 3), (11, 3), (10, 4), (11, 4), (8, 4), (13, 4),
                           (1, 11), (2, 11), (20, 11), (19, 11), (1, 13), (20, 13)}), "#ffb87a")


CAT_STYLES = {  # base, shade, outline, eyes/mouth, cheeks, pattern, extra parts
    "mochi": ("#f2faff", "#cbe6fa", "#5aa2da", "#36598a", "#ffb3d1", None, ()),
    "yume": ("#fdf6ff", "#dcd6ff", "#7b7fd6", "#4c50a8", "#ffa9d0", _yume, ()),
    "mikan": ("#ffe6cf", "#ffcfa6", "#e2895a", "#7a4632", "#ff9eae", _mikan, ()),
    "dinocat": ("#e6fbf0", "#bdebd4", "#46b487", "#2a6e52", "#ffadc8", None,
                ((local({(10, 1), (11, 1), (9, 2), (10, 2), (11, 2), (12, 2)}), "#ffb0cc"),)),
}


def build_cat(kind):
    base, shade, edge, eye, cheek, deco, extra = CAT_STYLES[kind]
    cm, mask = compose([*extra, (local(JELLY), base)], edge)
    paint(cm, mask, local(INNER_EAR), "#ffd0e4")
    paint(cm, mask, local(SHADE), shade)
    if deco:
        deco(cm, mask)
    paint(cm, mask, local(HILITE), WHITE)
    for c in WHISKERS:
        cm.setdefault(c, WHISKER_PINK)
    return {**cm, **dict.fromkeys(local(CHEEKS), cheek)}, eye


WAIST = 13                 # everything above this row dips by one cell when a cat breathes


def alive(cm, mouth, wide, shut, asleep, delay, waist, left=0, extra=""):
    """Make a character breathe and blink. The part above row `waist` and right of column `left` dips by one cell.

    `mouth` is in half cells, `wide` and `shut` are the open and closed eyes. `delay` keeps a row of characters out of step.
    `extra` is anything else that moves with the head.
    """
    top = {c: v for c, v in cm.items() if c[1] <= waist and c[0] >= left}
    rest = {c: v for c, v in cm.items() if c[1] >= waist or c[0] < left}
    face = at(0, 0, .5, paths(mouth))
    face += paths(shut) if asleep else group(paths(wide), "eo", delay) + group(paths(shut), "ec", delay)
    return paths(rest) + group(extra + paths(top) + face, "sl" if asleep else "br", delay)


def cat(kind, x, y, sc, asleep, delay=0):
    """A whole jelly cat."""
    cm, eye = build_cat(kind)
    wide, shut = (dict.fromkeys(local(v), eye) for v in (EYES_OPEN, EYES_SHUT))
    mouth = {(hx + 2 * OX, hy + 2 * OY): eye for hx, hy in MOUTH_HALF}
    return at(x, y, sc, alive(cm, mouth, wide, shut, asleep, delay, WAIST))


# ------------------------------------------------------------------ small sprites
HEART = [".##.##.", "#######", "#h#####", ".#####.", "..###..", "...#..."]
SPARK = ["..#..", "..#..", "##o##", "..#..", "..#.."]
FLOWER = [".p.", "pyp", ".p."]


def heart(x, y, sc, col=PINK):
    return at(x, y, sc, paths(rows_cm(HEART, {"#": col, "h": WHITE})))


def flowers(T, spots):
    """Little flowers on stems, growing up from (x, y) in cells."""
    cm = {}
    for i, (x, y) in enumerate(spots):
        cm.update({(x, y): T["tuft"], (x, y - 1): T["tuft"], (x + 1, y): T["tuft"]})
        cm.update(rows_cm(FLOWER, {"p": (PINK, WHITE, LAV, BUT)[i % 4], "y": BUT_D if i % 4 == 3 else BUT}, x - 1, y - 4))
    return paths(cm)


# ------------------------------------------------------------------ skill icons
# One small object per skill that hints at the tool, never a face. They are drawn on a half-cell grid: `fine` turns
# whole cells into half cells, and the rounder ones (scipy, matplotlib) use the half cells directly.
def fine(cm):
    return {(2 * x + i, 2 * y + j): c for (x, y), c in cm.items() for i in (0, 1) for j in (0, 1)}


def blob(cells, base, light, shade, edge, lit=.45):
    """Outlined body, lit from the top left."""
    cx = sum(x for x, _ in cells) / len(cells) + .5
    cy = sum(y for _, y in cells) / len(cells) + .5
    r = max(math.hypot(x + .5 - cx, y + .5 - cy) for x, y in cells)
    cm = {c: edge for c in ring(cells)}
    for x, y in cells:
        d = ((x + .5 - cx) * .55 + (y + .5 - cy)) / r
        cm[(x, y)] = light if d < -lit else shade if d > lit else base
    return cm


def _python():                                                           # two interlocking snakes
    blue = {(x, y) for x in range(4, 11) for y in range(4)} - {(4, 0), (10, 0), (4, 3), (5, 3), (6, 3), (7, 3)}
    blue |= {(x, y) for x in range(11) for y in range(4, 7)} | {(x, y) for x in range(3) for y in range(7, 11)}
    blue -= {(0, 4), (0, 10), (10, 6)}
    yellow = {(14 - x, 14 - y) for x, y in blue}
    return fine({**blob(blue, "#6fb1ee", "#a6d2fa", "#5b9fe0", "#3f72b3"),
                 **blob(yellow, "#ffdc78", "#fff0bf", "#f8ca5e", "#bf8526")})


def _sql():                                                              # a sushi roll shaped like a database
    pal = {"#": "#356555", "w": "#fffaf0", "g": "#efe3d0", "s": "#ff9a6b", "y": "#ffe08a", "n": "#5d9c86", "l": "#a5d9c5"}
    return fine(rows_cm(["...########...", ".##wwwwwwww##.", "#wwwwsssswwww#", "#wwwssyysswww#", "#gwwwsssswwwg#",
                         "##ggwwwwwwgg##", "#n##########n#", "#nnnnnnnnnnnn#", "#lnnnnnnnnnnl#", "#nllnnnnnnlln#",
                         "#nnnllllllnnn#", "#lnnnnnnnnnnl#", "#nllnnnnnnlln#", "#nnnllllllnnn#", ".##nnnnnnnn##.",
                         "...########..."], pal))


def _r():
    fm = fine(blob(ell(7.5, 7.5, 6.6, 6.6), "#f7cf94", "#ffe4b8", "#e6ae67", "#b07a42"))
    fm.update(fine({c: "#dcebff" for c in ell(7.5, 7.5, 4.8, 4.8)}))
    fm.update(fine({(x + 5, y + 4): "#4a78cf" for x, y in rows_cells(FONT["R"])}))
    for c, col in {(2, 5): PINK, (12, 4): MINT_D, (11, 12): PINK, (3, 11): BUT_D, (8, 1): MINT_D}.items():
        fm.update(fine({c: col}))
    return fm


def _javascript():                                                       # a block of butter with the JS mark
    cells = {(x, y) for x in range(1, 15) for y in range(1, 15)} - {(1, 1), (14, 1), (1, 14), (14, 14)}
    cm = blob(cells, "#ffe169", "#fff3b8", "#f8cc45", "#b98a1d", .62)
    for ox, rows in ((4, ["...#", "...#", "...#", "...#", "#..#", "#..#", ".##."]),
                     (9, [".###", "#...", "#...", ".##.", "...#", "...#", "###."])):
        cm.update({(x + ox, y + 6): "#7a5510" for x, y in rows_cells(rows)})
    return fine(cm)


def _html():                                                             # the HTML5 shield
    pal = {"#": "#c4552a", "o": "#ffa673", "O": "#f78a52", "w": "#fffaf2"}
    return fine(rows_cm(["##############", "#ooooooOOOOOO#", "#oowwwwwwwwOO#", "#oowwwwwwwwOO#", "#oowwooOOOOOO#",
                         "#oowwwwwwwOOO#", "#oowwwwwwwwOO#", "#ooooooOOwwOO#", "#oowwooOOwwOO#", "#oowwwwwwwwOO#",
                         "#ooowwwwwwOOO#", ".#oooooOOOOO#.", ".#oooooOOOOO#.", "..##oooOOO##..", "....##oO##....",
                         "......##......"], pal))


def _css():                                                              # a cupcake, because CSS is the frosting
    pal = {"r": "#ff5f8d", "w": "#ffd0de", "#": "#4f7fb5", "f": "#8ccbf5", "F": "#c4e6fd", "p": "#ffb3cd", "P": "#ffd6e4",
           "e": "#7d68c9", "u": "#efe9ff", "v": "#cdbbff", "y": "#ffe08a"}
    return fine(rows_cm([".....rr.rr.....", ".....rwrrr.....", "......rrr......", "....###r###....", "...#PPpppff#...",
                         "..#PpppfyffF#..", "..#ffffffppp#..", ".#FFyffpppppp#.", ".#fffpppppyff#.", "..###########..",
                         "..euvvuvuvvue..", "..euvvuvuvvue..", "..euvvuvuvvue..", "...evvuvuvve...", "...eeeeeeeee..."], pal))


def _pytorch():                                                          # the torch's flame
    pal = {"#": "#d9502b", "o": "#ff8f52", "y": "#ffd96f", "w": "#fff6cf"}
    return fine(rows_cm(["......#......", ".....#o#.....", ".....#oo#....", "....#ooo#....", "..#.#oooo#...",
                         ".#o##ooooo#..", ".#ooooyooo#..", "#ooooyyoooo#.", "#oooyyyyooo#.", "#ooyyyyyyooo#",
                         "#ooyywwyyyoo#", "#ooyywwwyyoo#", ".#ooywwwyoo#.", "..#ooyyyoo#..", "...#######..."], pal))


def _sklearn():                                                          # orange and blue, like its logo
    cm = {**blob(ell(6.3, 9, 5.8, 5.8), "#ffb25e", "#ffd49a", "#f79a42", "#c96f1d"),
          **{(6, 2): "#5fae62", (7, 1): "#8fd88a", (8, 1): "#8fd88a", (8, 0): "#5fae62", (9, 1): "#5fae62"},
          **dict.fromkeys(((3, 10), (6, 8), (5, 12)), "#e8842f")}
    cm.update(blob(ell(12.5, 11.5, 3.3, 3.3), "#86aaf0", "#b9cffb", "#6489d6", "#41619f"))
    cm.update(dict.fromkeys(((12, 9), (11, 10), (12, 10), (13, 10), (12, 11)), "#41619f"))
    return fine(cm)


def _pandas():                                                           # bamboo, a panda's favourite
    cm, dark, light = {}, "#3f8f55", "#8fd486"
    for x0, top in ((3, 0), (9, 3)):
        for y in range(top, 16):
            if (y - top) % 5:
                cm.update({(x0, y): dark, (x0 + 1, y): "#c5efb4", (x0 + 2, y): light, (x0 + 3, y): dark})
            else:
                cm.update(dict.fromkeys([(x, y) for x in range(x0 - 1, x0 + 5)], dark))
    for x, y, way in ((2, 4, -1), (2, 9, -1), (13, 7, 1), (13, 12, 1)):  # leaves grow from the joints
        for i in range(3):
            cm.update({(x + way * i, y - i): dark, (x + way * (i + 1), y - i): light})
    return fine(cm)


def _numpy():                                                            # a cube of numbers: an array
    pal = {"#": "#3f72b3", "t": "#d6edff", "f": "#93c8f8", "r": "#639fe0", "y": "#ffe08a"}
    return fine(rows_cm(["...#############", "..#ttt#ttt#ttt##", ".#ttt#ttt#ttt#r#", "#############rr#", "#fff#fff#fff#rr#",
                         "#fff#fff#fff#r##", "#fff#fff#fff##r#", "#############rr#", "#fff#yyy#fff#rr#", "#fff#yyy#fff#r##",
                         "#fff#yyy#fff##r#", "#############rr#", "#fff#fff#fff#rr#", "#fff#fff#fff#r#.", "#fff#fff#fff##..",
                         "#############..."], pal))


def _scipy():
    cells = {(x, y) for x in range(-1, 32) for y in range(-1, 32)
             if math.hypot(x - 14.5, y - 14.5) <= 11.9 + 2 * abs(math.cos(5 * math.atan2(y - 14.5, x - 14.5)))}
    edge = {c: "#8ea6cf" for c in ring(cells) | ring(ring(cells) | cells)}
    fm = {**edge, **{(x, y): "#e8effb" if (x - 14.5) * .5 + (y - 14.5) > 8 else WHITE for x, y in cells}}
    for i in range(400):
        a = i / 400 * 3.9 * math.pi
        r = 1 + a * .7
        x, y = 14.5 + r * math.cos(a + 2.4), 14.5 + r * math.sin(a + 2.4)
        fm.update({(round(x) + p, round(y) + q): "#7fb2f0" for p in (0, 1) for q in (0, 1)})
    return fm


def _polars():                                                           # an ice pop from the north
    pal = {"#": "#5f8fbd", "o": "#a9d8f7", "l": "#d6eefd", "s": "#8cc4ee", "w": WHITE, "t": "#f3cfa0", "T": "#b98a55"}
    return fine(rows_cm(["...######...", "..#llllll#..", ".#llooooos#.", ".#looowoos#.", ".#lowowows#.", ".#loowwwos#.",
                         ".#lwwwwwww#.", ".#loowwwos#.", ".#lowowows#.", ".#looowoos#.", ".#ooooooss#.", ".##########.",
                         "....TttT....", "....TttT....", "....TttT....", ".....TT....."], pal))


def _matplotlib():                                                       # a pie chart with one slice pulled out
    fm, cx, cy = {}, 14, 17
    wedges = [(0, 95, "#ff9dbd"), (95, 180, "#cdbbff"), (180, 245, "#ffd772"), (245, 308, "#8edcb3"), (308, 360, "#8ccbf5")]
    for a0, a1, col in wedges:
        out = 3 if a1 == 360 else 0
        cells = {(x, y) for x in range(-2, 36) for y in range(-2, 36)
                 if math.hypot(x + .5 - cx, y + .5 - cy) <= 13
                 and a0 <= math.degrees(math.atan2(y + .5 - cy, x + .5 - cx)) % 360 < a1}
        part = dict.fromkeys(ring(cells) | ring(ring(cells) | cells), "#b9764a")
        part.update({(x, y): "#f0b478" if math.hypot(x + .5 - cx, y + .5 - cy) > 11 else col for x, y in cells})
        part = {(x + out, y - out): c for (x, y), c in part.items()}
        fm = {**part, **fm} if out else {**fm, **part}
    return fm


def _powerbi():                                                          # rising bars
    cm = {}
    for x0, top, light, base, shade in ((1, 8, "#fff0b8", "#ffe59a", "#f7d470"), (6, 4, "#ffeeb0", "#ffd75e", "#f2c23f"),
                                        (11, 0, "#ffe2a0", "#fbc241", "#eaa928")):
        cells = {(x, y) for x in range(x0, x0 + 4) for y in range(top + 1, 15)}
        cm.update(dict.fromkeys(ring(cells), "#b67a16"))
        cm.update({(x, y): light if x == x0 or y == top + 1 else shade if x == x0 + 3 else base for x, y in cells})
    return fine(cm)


def _excel():                                                            # a sheet of cells with an X
    cm, dark = {}, "#4a8a50"
    for i in range(3):
        for j in range(3):
            cells = {(5 * i + a, 5 * j + b) for a in range(4) for b in range(4)}
            cm.update(dict.fromkeys(ring(cells, True), dark))
            cm.update({(x, y): "#c9efbf" if y == 5 * j or x == 5 * i else "#9ddc98" for x, y in cells})
    cm.update({(x, y): "#3f9155" if y < 10 else "#378249" for x in range(-1, 8) for y in range(3, 12)})
    cm.update({(x + 1, y + 5): WHITE for x, y in rows_cells(["#...#", ".#.#.", "..#..", ".#.#.", "#...#"])})
    return fine(cm)


def _spss():                                                             # a bell curve, naturally
    tall = [2, 2, 3, 4, 6, 8, 10, 11, 12, 12, 11, 10, 8, 6, 4, 3, 2, 2]
    cells = {(x, y) for x, t in enumerate(tall) for y in range(13 - t, 13)}
    cm = {(x, y): "#ff9dbd" if (x, y - 1) not in cells else "#ffc4d6" if x % 4 in (0, 1) else "#fff3f6" for x, y in cells}
    return fine({**dict.fromkeys(ring(cells), "#d4688a"), **cm})


def _nosql():                                                            # a leaf, as on the document database
    cells = {(x, y) for x in range(17) for y in range(17)
             if math.hypot(x - 1.8, y - 1.8) <= 11.5 and math.hypot(x - 13.2, y - 13.2) <= 11.5}
    cm = {**dict.fromkeys(ring(cells), "#4a9a58"), **{(x, y): "#b9f0a5" if x + y < 15 else "#83d284" for x, y in cells}}
    veins = [(i, 15 - i) for i in range(3, 12)] + [(5, 9), (5, 8), (7, 10), (8, 10), (8, 6), (8, 5), (10, 7), (11, 7)]
    return fine({**cm, **dict.fromkeys(veins + [(1, 14), (0, 15), (-1, 16)], "#4a9a58")})


def _docker():                                                           # a whale that carries containers
    pal = {"#": "#3f7fbd", "o": "#86c6f7", "l": "#d9efff", "L": "#b5dffc", "g": "#a8e6c4", "G": "#6cc79b", "p": "#ffb3cd",
           "P": "#f286a8", "y": "#ffe08a", "Y": "#ecc052", "v": "#cdbbff", "V": "#a58ff0"}
    return fine(rows_cm([".....ggg..........", ".....GGG..........", "..pppyyyvvv.......", "..PPPYYYVVV..##.##",
                         ".###########.#ooo#", "#LLLLLLoooo#.#o#.", "#LLoooooooooo#oo#.", "#Looooooooooooo#..",
                         "#oooooooooooooo#..", "#ooooooooooooo#..", ".#llllllllloo#...", "..#llllllllll#....",
                         "...##########....."], pal))


def _neo4j():                                                            # three nodes on one edge
    cm = {(round(-1 + i), round(16 - i * .8)): "#c08a55" for i in range(20)}
    ball = {(x, y) for x in range(5) for y in range(5)} - {(0, 0), (4, 0), (0, 4), (4, 4)}
    for ox, oy, cols in ((1, 10, ("#a6e3a1", "#d0f5c9", "#83cf86", "#4f9e5a")), (6, 6, ("#fffaf2", WHITE, "#efe4d6", "#b7a48f")),
                         (11, 2, ("#ffb3cd", "#ffd9e6", "#f796b8", "#d4688a"))):
        cm.update(blob({(x + ox, y + oy) for x, y in ball}, *cols, .4))
        cm[(ox + 1, oy + 1)] = WHITE
    return fine(cm)


def _mystery():
    wrap = {(x, y) for x in range(0, 4) for y in range(16) if abs(y - 7.5) < 4.6 - x} | \
           {(15 - x, y) for x in range(0, 4) for y in range(16) if abs(y - 7.5) < 4.6 - x}
    fm = fine(blob(wrap, "#e3d8ff", "#f1ebff", "#cdbbff", "#8f7bc9"))
    fm.update(fine(blob(ell(8, 8, 5.2, 5.2), "#d3c4ff", "#ebe3ff", "#b9a5f5", "#8f7bc9")))
    fm.update(fine({(x + 5, y + 4): WHITE for x, y in rows_cells(FONT["?"])}))
    return fm


ICONS = {
    "python": _python, "sql": _sql, "r": _r, "javascript": _javascript, "html": _html, "css": _css,
    "pytorch": _pytorch, "scikit-learn": _sklearn, "pandas": _pandas, "numpy": _numpy, "scipy": _scipy,
    "polars": _polars, "matplotlib": _matplotlib, "power bi": _powerbi, "excel": _excel, "spss": _spss,
    "nosql": _nosql, "docker": _docker, "neo4j": _neo4j, "???": _mystery}


def place(fm, cx, cy, sc, standing=False):
    """Centre a half-cell drawing on (cx, cy), or stand it on that spot. `sc` is px per whole cell."""
    xs, ys = [c[0] for c in fm], [c[1] for c in fm]
    x, y = (min(xs) + max(xs) + 1) / 2, max(ys) + 1 if standing else (min(ys) + max(ys) + 1) / 2
    return at(round(cx - x * sc / 2), round(cy - y * sc / 2), sc / 2, paths(fm))


# ------------------------------------------------------------------ picnic snacks
def smile(fm, x1, x2, y, asleep, blush=BLUSH):
    """Eyes in columns x1 and x2 (closed when asleep), blush beside them and the cats' tiny ω mouth in between."""
    for x in (x1, x2):
        fm.update({(2 * x - 1 + i, 2 * y + 2): INK for i in range(4)} if asleep else fine({(x, y): INK, (x, y + 1): INK}))
    fm.update(fine({(x, y + 2): blush for x in (x1 - 2, x1 - 1, x2 + 1, x2 + 2) if (2 * x, 2 * y + 4) in fm}))
    fm.update({(x1 + x2 - 2 + i, 2 * y + 3 + j): INK for i, j in ((0, 0), (2, 0), (3, 0), (5, 0), (1, 1), (4, 1))})
    return fm


def onigiri(asleep):
    cells = {(x, y + 1) for y, w in enumerate((2, 3, 4, 4, 5, 5, 6, 6, 7, 7, 7, 6)) for x in range(8 - w, 8 + w)}
    fm = fine(blob(cells, "#fffdf8", WHITE, "#efe6da", "#b7a48f", .6))
    fm.update(fine({(x, y): "#4f6f66" if y > 10 else "#64877c" for x in range(5, 11) for y in range(9, 13)}))
    return smile(fm, 5, 10, 5, asleep)


def berry(asleep):
    cells = {(x, y) for y in range(2, 14) for x in range(14) if abs(x + .5 - 7) < 5.8 * math.sqrt(max(0, 1 - ((y - 5) / 9) ** 2))}
    fm = fine(blob(cells, "#ff7f9c", "#ffa7ba", "#ee5f81", "#c23f62"))
    fm.update({(2 * x, 2 * y): "#ffe9a8" for x, y in ((3, 10), (10, 9), (7, 12), (5, 4), (9, 5), (2, 6), (11, 6), (6, 10))})
    fm.update(fine(rows_cm(["...g..g..g...", ".gGgGgGgGgGg.", "..gG.gG.gG..."], {"g": "#5fae62", "G": "#8fd88a"})))
    return smile(fm, 4, 9, 6, asleep, "#ffc2ce")


# ------------------------------------------------------------------ 1 · banner
# Chubby letters with three-cell strokes. Row 0 is the top of the small letters; the number is the glyph's first row.
_ROUND = "###...### " * 3
LETTERS = {ch: (top, rows.split()) for ch, (top, rows) in {
    'a': (0, f"..####### .######## ######### {_ROUND} ######### .######## ..###.###"),
    'd': (-3, f"......### ......### ......### ..####### .######## ######### {_ROUND} ######### .######## ..#######"),
    'h': (-3, f"###...... ###...... ###...... #######.. ########. ######### {_ROUND} {_ROUND}"),
    'i': (0, "### " * 9),
    'm': (0, "#############.. ##############. ############### " + "###...###...### " * 6),
    'n': (0, f"#######.. ########. ######### {_ROUND} {_ROUND}"),
    'o': (0, f"..#####.. .#######. ######### {_ROUND} ######### .#######. ..#####.."),
    'p': (0, f"#######.. ########. ######### {_ROUND} ######### ########. #######.. ###...... ###...... ###......"),
    'r': (0, "###.### ####### ####### #####.. " + "###.... " * 5),
    's': (0, ".####### ######## ###..... #######. ######## .####### .....### ######## #######."),
    ',': (6, "### ### ### .## ##."),
    "'": (-4, "### ### .## ##."),
}.items()}
KERN = {"i,": 1, "i'": 3, "'m": 0}   # cells before the second letter of a pair, 2 for every other pair


def title(s, cx, y, sc, T):
    """Glossy pink letters with an outline, and hearts for dots."""
    cm, x, prev = {}, 0, ""
    base, light, dark = T["letter"]
    for ch in s:
        if ch == " ":
            x, prev = x + 6, ""
            continue
        x += KERN.get(prev + ch, 2) if prev else 0
        top, rows = LETTERS[ch]
        body = {(x + i, top + j) for i, j in rows_cells(rows)}
        cm.update({(a, b): light if (a, b - 1) not in body else dark if (a, b + 1) not in body else base for a, b in body})
        if ch == "i":
            cm.update(rows_cm(["##.##", "#o###", ".###.", "..#.."], {"#": T["dot"], "o": "#ffd0de"}, x - 1, -5))
        x, prev = x + len(rows[0]), ch
    ink = ring(cm)
    halo = ring({*cm, *ink}, True) if T["halo"] else ()
    return at(round(cx - x * sc / 2), y, sc, paths({**dict.fromkeys(halo, T["halo"]), **dict.fromkeys(ink, T["outline"]), **cm}))


def sky(bands, w, h):
    """Flat bands with a dithered seam between them, each seam just one dashed line."""
    out = ""
    for i, col in enumerate(bands):
        y = round(i * h / len(bands))
        out += rect(0, y, w, round((i + 1) * h / len(bands)) - y, col)
        out += f'<path d="M{i % 2} {y - .5}h{w}" stroke="{col}" stroke-dasharray="1 1"/>' if i else ""
    return out


def meadow(T, w, h, top, tufts):
    """Grass below the curve `top(x)` with a darker edge, as in the first version of this banner."""
    line = [round(top(x)) for x in range(w)]
    cm = {(x, y): T["lip"] if y == line[x] else T["near"] for x in range(w) for y in range(line[x], h)}
    cm.update({q: T["tuft"] for x, y in tufts for q in ((x, y), (x + 1, y - 1), (x + 2, y))})
    return paths(cm)


CLOUD = ["........######........", "......##########......", "...###############....", ".####################.",
         "######################", "######################", ".####################."]
MOON = ["....###....", "..####.....", ".####......", ".###.......", "####.......", "####.......", "####.......",
        ".####....#.", ".#########.", "..#######..", "....###...."]
STARS = ((8, 8), (20, 27), (6, 36), (36, 4), (66, 3), (99, 4), (131, 3), (160, 30), (150, 24), (12, 18))


def zzz(x, y, sc, delay):
    return at(x, y, sc, group(paths(rows_cm(["####", "...#", "..#.", ".#..", "####"], {"#": LAV})), "zz", delay))


def bubble(x, y, label, tail):
    """A speech bubble in px. Its tail sits `tail` px from the left edge, or from the right edge if negative."""
    w, h, s = tw(label, 3) + 26, 36, 3
    rows = ["#oooo#", ".#ooo#", "..#oo#", "...##."]
    point = paths(rows_cm(rows if tail < 0 else [r[::-1] for r in rows], {"#": PL, "o": WHITE}))
    return (card(x, y, w, h, WHITE, PL, s) + at(x + tail + (w if tail < 0 else 0), y + h - s, s, point)
            + text(label, x + 13, y + 9, 3, PL, True))


def picnic(T):
    """The cats have a picnic, or sleep under the moon. w, h and c: a grid of 168 x 67 cells of 5 px."""
    w, h, c, night = 168, 67, 5, T["night"]
    page = f'<clipPath id="b"><path d="{ppath(0, 0, W, h * c, c, (3, 1, 1))}"/></clipPath>'
    s = sky(T["sky"], w, 55)
    if night:
        s += paths({**dict.fromkeys(STARS, "#8f82c9"), **rows_cm(MOON, {"#": "#ffe9a8"}, 155, 5)})
    else:
        s += paths({**rows_cm(CLOUD, {"#": WHITE}, -9, 5), **rows_cm(CLOUD, {"#": WHITE}, 154, 24)})
        for x, y, col in ((9, 20, BUT), (158, 6, WHITE), (161, 15, PINK)):
            s += paths(rows_cm(SPARK, {"#": col, "o": WHITE}, x, y))
    s += paths({(x, y): T["far"] for x in range(w) for y in range(round(50 - 3 * math.sin(x / 23 + .4)), 57)})
    s += meadow(T, w, h, lambda x: 52.5 + 1.2 * math.sin(x / 21 + 2), ((9, 58), (34, 64), (93, 63), (134, 64), (158, 59)))
    s += flowers(T, ((5, 65), (14, 62), (47, 65), (80, 65), (122, 65), (152, 63), (162, 65)))
    s = at(0, 0, c, s)
    # the picnic: cat, snack, cat, snack, cat
    for k, (kind, x) in enumerate((("mochi", 19), ("yume", 70), ("mikan", 121))):
        s += cat(kind, x * c, 38 * c, c, night, k * 1.7)
        s += zzz((x + 25) * c + 4, 166, 4, k * 1.3) if night else ""
    s += place(onigiri(night), 58.5 * c, 60 * c, 4, True) + place(berry(night), 109.5 * c, 60 * c, 4, True)
    if not night:
        # they talk one at a time
        for k, args in enumerate(((20, 157, "meow~", -30), (474, 161, "nya!", 6), (508, 161, "purr ♥", -30))):
            s += group(bubble(*args), "say", -4 * k % 12)
    s += title("hi, i'm sidaporn", W // 2, 57, c, T)
    s += ctext("data scientist ♥ data analyst ♥ ai engineer", W // 2, 128, 3, T["ink"], True)
    css = (".zz{animation:zz 5.2s ease-out infinite}@keyframes zz{0%{transform:translateY(2px);opacity:0}20%,60%{opacity:1}"
           "100%{transform:translateY(-2px);opacity:0}}" if night else
           ".say{animation:say 12s steps(1) infinite}@keyframes say{0%{opacity:1}26%,100%{opacity:0}}")
    label = ("hi, i'm sidaporn. data scientist, data analyst, ai engineer. Three jelly cats "
             + ("asleep on a hill under the moon" if night else "having a picnic on a green hill"))
    return svg(W, h * c, f'<g clip-path="url(#b)">{s}</g>', label, css, "" if night else ".say~.say{opacity:0}", page)


# ------------------------------------------------------------------ 2 · typing box
LINES = ["hi! i'm sidaporn ~ nice to meet you", "data science student at kmitl",
         "i turn messy data into cute insights", "curious about ai, nlp and llms",
         "always learning (and snacking)"]


def typing(T):
    h, x0, y0, sc = 96, 76, 46, 4
    slot, total = 5, 5 * len(LINES)
    body = cat_box(h, T["typing"], T) + heart(28, 48, 4)
    css, still = "", ""
    for i, s in enumerate(LINES):
        # a curtain in the colour of the box slides off the line and stops after every letter
        stops = "".join(f"{slot * .45 / total * 100 * k / len(s):.2f}%{{transform:translateX({tw(s[:k], sc) + 6}px)}}"
                        for k in range(1, len(s) + 1))
        when = f"{total}s steps(1) {(i - len(LINES)) * slot}s infinite"
        css += (f".l{i}{{animation:l {when}}}.c{i}{{visibility:visible;animation:c{i} {when}}}"
                f"@keyframes c{i}{{0%{{transform:none}}{stops}100%{{transform:translateX({tw(s, sc) + 6}px)}}}}")
        still += f".l{i}{{opacity:{int(i == 0)}}}"
        curtain = rect(x0 - 2, 30, W, 60, T["typing"]) + group(rect(x0, y0 - 2, 12, 34, PINK), "bl")
        body += (f'<g class="l{i}" clip-path="url(#t)">{text(s, x0, y0, sc, T["ink"])}'
                 f'<g class="c{i}" visibility="hidden">{curtain}</g></g>')
    css += f"@keyframes l{{0%{{opacity:1}}{100 / len(LINES):.2f}%{{opacity:0}}}}"
    clip = f'<clipPath id="t"><rect x="{x0 - 2}" y="28" width="{W - x0 - 14}" height="64"/></clipPath>'
    return svg(W, h, body, " / ".join(LINES), css, still, clip)


# ------------------------------------------------------------------ 3 · buttons
STAR = ["...#...", "...#...", "#######", ".#####.", ".#####.", ".##.##."]
GEM = [".#####.", "#hoooo#", "#ooooo#", ".#ooo#.", "..#o#..", "...#..."]
LETTER = ["#######", "##hhh##", "#h#h#h#", "#hh#hh#", "#hhhhh#", "#######"]
PAPER = [".####..", ".#hh##.", ".#hhh#.", ".#hhh#.", ".#hhh#.", ".#####."]
PAW = ["..#.#..", "#.#.#.#", "#.....#", "..###..", ".#####.", ".##.##."]
BUTTONS = {  # label, icon, face colour, lip colour
    "about": ("about", HEART, PINK_L, PINK), "projects": ("projects", STAR, SKY_L, SKY_D),
    "skills": ("skills", GEM, LAV_L, LAV_D), "contact": ("contact", LETTER, PEACH, PEACH_D),
    "linkedin": ("linkedin", PAW, SKY_L, SKY_D), "email": ("email", LETTER, PINK_L, PINK),
    "cv": ("my cv", PAPER, MINT_L, MINT_D)}


def button(label, icon, face, lip):
    """A chunky key with cat ears and a coloured lip, on a grid of 3 px cells."""
    w, h = math.ceil((tw(label, 2) + 62) / 3), 14
    pill = {(x + 1, y + 4) for x, y in tile(w, h)} - {(1, 5), (w, 5), (1, h + 2), (w, h + 2)}
    ear = {(x + 2, y + 1) for x, y in rows_cells(["...#....", "..###...", ".#####.."])}
    shape = pill | ear | {(w + 1 - x, y) for x, y in ear}
    cm = {**dict.fromkeys(ring(shape), PL), **{c: lip if c[1] > h + 1 else face for c in shape}}
    cm.update(dict.fromkeys(((5, 2), (5, 3), (w - 4, 2), (w - 4, 3)), lip))
    wide = (w + 4) * 3                                                   # with a little air on both sides
    x = round((wide - tw(label, 2) - 24) / 2)
    picto = paths(rows_cm(icon, {"#": PINK_D if icon is HEART else PL, "h": WHITE, "o": lip}))
    body = at(3, 0, 3, paths(cm)) + at(x, 24, 2, picto) + text(label, x + 24, 23, 2, PL, True)
    return svg(wide, (h + 5) * 3, body, label + " button")


# ------------------------------------------------------------------ 4 · player card
PLAYER = [("player", "sidaporn j."), ("class", "data scientist"), ("guild", "KMITL DSBA"), ("quest", "ai engineer")]
MOVES = [["llm agents", "rag eval"], ["clustering", "dashboards"]]


def player_card(T):
    h, night = 320, T["night"]
    body = cat_box(h, T["page"], T)
    # portrait
    body += card(28, 48, 196, 244, T["wall"], T["edge"], 4)
    body += at(36, 56, 4, paths(dict.fromkeys(ell(22.5, 26.5, 19.7, 19.7), T["spot"])))
    body += cat("mochi", 42, 100, 6, night, .3) + heart(188, 64, 3, T["accent"])
    body += card(98, 272, 56, 36, BUT, T["edge"], 4) + ctext("P1", 126, 283, 2, PL, True)
    # stats
    for i, (key, value) in enumerate(PLAYER):
        y = 52 + i * 41
        body += text(key, 252, y, 4, T["accent"]) + text(value, 400, y, 4, T["ink"])
    body += text("moves", 252, 224, 4, T["accent"])
    for r, row in enumerate(MOVES):
        x = 400
        for c, move in enumerate(row):
            y, wide = 216 + r * 40, (196, 208)[c]
            body += card(x, y, wide, 36, T["chips"][2 * r + c], T["edge"]) + ctext(move, x + wide // 2, y + 8, 3, T["ink"])
            x += wide + 8
    # hearts and mood
    body += "".join(heart(686 + k * 26, 54, 3) for k in range(4)) + group(heart(790, 54, 3), "bl")
    mood = "asleep" if night else "online"
    body += rect(686, 98, 12, 12, "#a48bf0" if night else MINT_D) + text(mood, 706, 94, 3, T["soft"])
    label = ". ".join(f"{k}: {v.strip('.')}" for k, v in PLAYER)
    return svg(W, h, body, f"Player card. {label}. moves: {', '.join(MOVES[0] + MOVES[1])}")


# ------------------------------------------------------------------ 5 · inventory
INVENTORY = {  # the pictures are in ICONS
    "languages": ["python", "sql", "r", "javascript", "html", "css"],
    "ml + data libs": ["pytorch", "scikit-learn", "pandas", "numpy", "scipy", "polars", "matplotlib"],
    "tools": ["power bi", "excel", "spss", "nosql", "docker", "neo4j", "???"]}


def inventory(T):
    x0, y0, sw, sh, dx, dy = 28, 88, 252, 44, 266, 51
    frame = lambda x, y, grow, col, w: (f'<path d="{ppath(x - grow, y - grow, sw + 2 * grow, sh + 2 * grow, 3, (2, 1))}" '
                                        f'fill="none" stroke="{col}" stroke-width="{w}"/>')
    rows = max(map(len, INVENTORY.values()))
    h = y0 + rows * dy + 17
    body = cat_box(h, T["window"], T)
    for c, (name, items) in enumerate(INVENTORY.items()):
        fill, deep = T["slots"][c]
        x = x0 + c * dx
        body += heart(x + 4, 54, 3, deep) + text(name, x + 34, 52, 3, T["ink"], True)
        for r in range(rows):
            y = y0 + r * dy
            if r < len(items):
                body += card(x, y, sw, sh, fill, T["edge"]) + place(ICONS[items[r]](), x + 32, y + sh // 2, 2)
                body += text(items[r], x + 60, y + 12, 3, T["ink"], True)
            else:                                                        # room for one more
                body += f'<g opacity=".45">{frame(x, y, -1, deep, 3)}</g>'
    # a cursor that hops down the columns
    stops = [(c * dx, r * dy) for c, items in enumerate(INVENTORY.values()) for r in range(len(items))]
    frames = "".join(f"{i / len(stops) * 100:.2f}%{{transform:translate({x}px,{y}px)}}" for i, (x, y) in enumerate(stops))
    body += f'<g class="cursor">{frame(x0, y0, 3, T["accent"], 4)}</g>'
    css = f".cursor{{animation:cursor {len(stops) * 1.5:.0f}s steps(1) infinite}}@keyframes cursor{{{frames}}}"
    label = ". ".join(f"{name}: {', '.join(items)}" for name, items in INVENTORY.items())
    return svg(W, h, body, "Inventory. " + label.replace(", ???", ""), css)


# ------------------------------------------------------------------ 6 · divider
def hearts():
    body = ""
    bloom = ["..pp..", ".pppp.", "ppyypp", "ppyypp", ".pppp.", "..pp.."]
    for i, x in enumerate(range(27, W, 56)):
        k = i // 2 % 2
        flower = paths(rows_cm(bloom, {"p": (LAV, BUT_D)[k], "y": (BUT, "#fff1b8")[k]}))
        body += at(x, 4, 2, flower) if i % 2 else heart(x, 4, 2, (PINK, MINT_D)[k])
    return svg(W, 20, body, "A row of hearts and flowers")


# ------------------------------------------------------------------ 7 · project pictures
def fossils(T):
    light, dark = ("#cfc6e6", "#7f709f") if T["night"] else ("#fffaf0", "#b98a62")
    ammonite = ["...#####..", "..#ooooo#.", ".#oo###oo#", "#oo#ooo#o#", "#o#oo#o#o#",
                "#o#o##o#o#", "#oo#oo#oo#", ".#oo##oo#.", "..#oooo#..", "...####..."]
    bone = [".##......##.", "#oo#....#oo#", "#ooo####ooo#", ".#oooooooo#.", "#ooo####ooo#", "#oo#....#oo#", ".##......##."]
    pal = {"o": light, "#": dark}
    return {**rows_cm(ammonite, pal, 58, 29), **rows_cm(bone, pal, 8, 31)}


LONG_NECK = ["..............................########...",
             ".............................#llllllll#..",
             "............................#lhhooooooo#.",
             "...........................#oohooooooooo#",
             "...........................#oooooooooooo#",
             "...........................#oooooooooooo#",
             "...........................#occooooooocc#",
             "...........................#ooooooooooo#.",
             "........................#.#oooooooooo##..",
             ".......................#p#oooooooo###....",
             "..##................#.#pppooooooo#.......",
             ".#ll#..........#...#p#llllooooooo#.......",
             ".#ool#....#...#p###pppooooooooooo#.......",
             ".#oooo#..#p###ppplllllooooossoooo#.......",
             "..#oooo##pppllllloooooooooooooooo#.......",
             "..#oooolllllooooooossooooooooooo#........",
             "...#ooooooooosooooossooooooooooo#........",
             "....#ooooooooooooooooooosoooooo#.........",
             ".....#oooooooooooooooooooooooo#..........",
             "......#ooooooooooowwwwoooooooo#..........",
             ".......##oooooooowwwwwwooooooo#..........",
             ".........###ooooowwwwwwooooosss#.........",
             "............#oooo#wwwww#oooo#ss#.........",
             "............#oooo#sss###oooo#ss#.........",
             "............#oooo#sss#.#oooo#ss#.........",
             "............#owow####..#owow###..........",
             ".............####.......####............."]


def dinosaur(asleep, delay=0):
    """A little long-neck, like Phuwiangosaurus, whose fossils were found in Thailand."""
    eye = "#1f5a43"
    cm = rows_cm(LONG_NECK, {"#": "#379b72", "o": "#b4edd0", "l": "#dcf9ea", "h": WHITE, "s": "#8fdab6", "w": "#f1fdf7",
                             "p": "#ffa9c9", "c": "#ff9fc0"})
    wide = {(x, y): eye for x in (31, 37) for y in (4, 5)}
    shut = {(x + i, 5): eye for x in (31, 37) for i in (-1, 0, 1)}
    mouth = {(67, 11): eye, (68, 12): eye, (69, 12): eye, (70, 11): eye}
    return alive(cm, mouth, wide, shut, asleep, delay, 10, 22)           # only the head and neck nod


def jurassic(T):
    """A dinosaur beside a volcano that puffs hearts, with fossils tucked into the soil."""
    night, w, h = T["night"], 97, 42
    s = sky(T["sky"][1:] if night else ["#ffe6d3", "#ffeddd", "#fff4e8", "#f4f6ec"], w, 28)
    lit, dim, lava = ("#7362a8", "#5d4d93", "#e58a74") if night else ("#c3a0d2", "#ac86bf", "#ff9a6b")
    peak = {}
    for y in range(10, 28):
        half = 4 + (y - 10) * .85
        peak.update({(x, y): lit if x < 76 - half * .1 else dim for x in range(round(76 - half), round(76 + half))})
    peak.update(rows_cm(["yyyyyyyy", ".o.oo.oo", "...o..o."], {"y": "#ffd772", "o": lava}, 72, 10))
    grass, tip = ("#3f7d6f", "#57a08c") if night else (MINT, "#8fdcb3")
    soil = ("#5a4a72", "#4e3f66") if night else ("#ecc9a6", "#dfb48d")
    ground = {(x, y): tip if y == 26 else grass if y < 29 - (x % 7 < 3) else soil[y > 35]
              for x in range(w) for y in range(26, h)}
    puff = group(paths(rows_cm(HEART, {"#": "#ff9dbd", "h": "#ff9dbd"})), "puff")
    s += paths(peak) + at(73.5, 2, 1, puff) + paths({**ground, **fossils(T)}) + at(10, 2, 1, dinosaur(night, 2))
    css = (".puff{animation:puff 5s linear infinite}@keyframes puff{0%{transform:translateY(7px);opacity:0}25%,60%{opacity:1}"
           "100%{transform:translate(-3px,-4px);opacity:0}}")
    return picture(s, w, h, T, "A little long-neck dinosaur beside a volcano that puffs hearts, with fossils in the ground", css)


def piscine(T):
    """Piscine is French for swimming pool, so the python goes for a swim in a doughnut ring."""
    night, w, h = T["night"], 97, 42
    s = sky(T["sky"][1:4] if night else ["#d9eeff", "#e6f4ff", "#f3faff"], w, 13)
    deck, seam, tiles = ("#4d4378", "#5f5390", ("#5a6fb5", "#8f86cf")) if night else ("#ffe9d2", "#f3cfae", ("#9fd8f7", WHITE))
    water, light, deep = ("#3f5fa8", "#6484cb", "#34508f") if night else ("#9fdef6", "#d2f3fd", "#7fcdec")
    s += rect(0, 12, w, 6, deck) + rect(0, 12, w, 1, seam)
    s += paths({(x, y): tiles[(x // 3 + y // 2) % 2] for x in range(w) for y in range(18, 22)}) + rect(0, 22, w, h - 22, water)
    ripples = [(x + i, y) for x, y in ((3, 25), (86, 34), (12, 38), (66, 36)) for i in range(7)]
    s += paths(dict.fromkeys(ripples + [(x - 4, y + 2) for x, y in ripples], light))
    # a 42 flag on the poolside
    flag = {(x, y): BUT for x in range(73, 86) for y in range(2, 11) if x > 73 or y < 5 or y > 7}
    flag.update({(x + 76, y + 4): PL for x, y in rows_cells(["#.#.##.", "#.#...#", "###.##.", "..#.#..", "..#.###"])})
    s += rect(86, 1, 1, 15, "#c08a55") + paths(flag)
    shadow = {(x + 14, y + 4) for y, row in enumerate(PYTHON) for x, ch in enumerate(row) if y > 24 and ch != "."}
    s += paths(dict.fromkeys(shadow, deep)) + at(14, 2, 1, python(night))
    return picture(s, w, h, T, "A yellow python with blue spots swimming in a pool, next to a 42 flag")


PYTHON = ["...........................#####..........................................",
          ".........................##lllll##........................................",
          ".......................##lllllllloo##.....................................",
          "......................#lhhhlooooooooo#....................................",
          ".....................#llhloooooooooooo#...................................",
          "....................#lloooooooooooooooo#..................................",
          "....................#loooooooooooooooooo#.................................",
          "..................###oooooooooooooooooooo#................................",
          ".................#l#ooooooooooooooooooooo#................................",
          ".................#o#soooooooooooooooooooo#................................",
          "................#oo#sooooooooooooooooooo#.................................",
          "................#ooo#ssoooooooooooooooo#..................................",
          "................#oooo#ssssooooooooooooo#..................................",
          "................#ooooo##sssssssssoooo##...................................",
          ".................#oooooo##sssssss####.....................................",
          ".................#sooobboo#######.........................................",
          "..................#sobbbboo#..............................................",
          "..................#soobboooo#.............................................",
          ".............######ooooooooo#.............................................",
          ".........####lllllloooooooooo#............................................",
          "......###lllllllllooooooooooo#............................................",
          "....##lllbbooooooobbooooooooo#............................................",
          "...#lllobbbbooooobbbboooooos#.........................................##..",
          "..#looooobbooooooobbooooooss#........................................#ll#.",
          "..#oooooooooooooooooooossss#..........###########....................#oo#.",
          ".#oooooooosssssssssssssss##........###lllllllllll###.................#oo#.",
          ".#ooooosssss#############........##llllooooooooooollll##............#ooo#.",
          ".#obbooo###....................##lllloooooobboooooooolll##..........#ooo#.",
          ".#bbbbooo#...................##llllooooooobbbbooooooooolll##.......#ooos#.",
          ".#obboooll###.............###lllloooooooooobbooooooobbooollll##..##loos#..",
          ".#ooooooollll##.......####llllloobbooooossssssssooobbbbooooolll##llooos#..",
          ".#oooooooooolll#######lllllooooobbbbossss######ssssobboooooooolllobboos#..",
          "..#sooooooooobblllllllobbooooooosbbssss##......##ssssooooobbooooobbbbs#...",
          "...#ssoooooobbbboooooobbbbooooossss####..........##sssssobbbbooooobbs#....",
          "....#sssooooobboooooooobboooossss##................###ssssbbsssssso##.....",
          ".....##ssssooooooooooooossssss###.....................####ssssssss#.......",
          ".......###sssssssssssssssss###............................########........",
          "..........#################..............................................."]


def python(asleep):
    """A long python in the two Python colours. By day it flicks its tongue."""
    eye, edge = "#3b2a3f", "#a3671d"
    cm = rows_cm(PYTHON, {"#": edge, "o": "#ffdc6b", "l": "#fff2b8", "h": WHITE, "s": "#f5bd49", "b": "#6aa9ee"})
    cm.update(dict.fromkeys([(x, y) for x in (28, 29, 30) for y in (8, 9)], "#ff9fb8"))
    cm.update(dict.fromkeys([(39, 6), (34, 9), (35, 10), (36, 10), (37, 10), (38, 9)], edge))       # nostril and smile
    wide = {(x, y): eye for x in (32, 33, 34) for y in (4, 5, 6, 7)}
    wide.update(dict.fromkeys([(32, 4), (33, 4), (32, 5)], WHITE))
    shut = dict.fromkeys([(31, 6), (32, 7), (33, 7), (34, 7), (35, 6)], eye)
    tongue = paths(dict.fromkeys([(42, 9), (43, 9), (44, 9), (45, 8), (46, 7), (45, 10), (46, 11)], "#f0527f"))
    return alive(cm, {}, wide, shut, asleep, 1, 14, extra=tongue if asleep else group(tongue, "fl"))


def picture(scene, w, h, T, label, css=""):
    """A framed scene. 396 px is exactly the inside of one half of GitHub's table."""
    pw, ph = w * 4 + 8, h * 4 + 8
    clip = f'<clipPath id="p"><path d="{ppath(4, 4, pw - 8, ph - 8, 4, (2, 1))}"/></clipPath>'
    body = f'<path d="{ppath(0, 0, pw, ph, 4, (2, 1))}" fill="{T["edge"]}"/><g clip-path="url(#p)">{at(4, 4, 4, scene)}</g>'
    return svg(pw, ph, body, label, css, defs=clip)


# ------------------------------------------------------------------ 8 · footer
def footer(T):
    night, w, h = T["night"], 210, 54
    s = sky(T["sky"], w, 40)
    s += paths({(x, y): T["far"] for x in range(w) for y in range(round(36 - 2 * math.sin(x / 19 + 1)), 42)})
    s += meadow(T, w, h, lambda x: 40.5 + .8 * math.sin(x / 15 + 2), ())
    s += flowers(T, [(x, 47 + 4 * (i % 2)) for i, x in enumerate(range(10, w - 4, 27))])
    # bunting by day, paper lanterns by night
    lantern, flag = [".###.", "ooooo", "owooo", "ooooo", ".###."], ["#######", ".#####.", "..###..", "...#..."]
    sag = lambda x: round(3 + 3 * math.sin(math.pi * ((x + 14) % 42) / 42))
    s += paths({(x, sag(x)): "#8f7fd0" if night else "#c9a9c6" for x in range(w)})
    for i, x in enumerate(range(3, w - 6, 18 if night else 9)):
        if night:
            col = ("#ff9d7a", "#ffd772", "#ff9dbd")[i % 3]
            glow = f'<path d="{cells_d(ell(2.5, 3, 5, 4.5))}" fill="{col}" opacity=".2"/>'
            s += at(x, sag(x + 2) + 1, 1, glow + paths(rows_cm(lantern, {"#": "#6b4a7f", "o": col, "w": "#fff4c7"})))
        else:
            s += paths(rows_cm(flag, {"#": (PINK, BUT, MINT, LAV, "#9fd4fa")[i % 5]}, x, sag(x + 3) + 1))
    # everyone walks home (at night they sleepwalk), and a second lap follows so the hill is never empty
    lap = 240
    s += '<g class="walk">' + "".join(at(33 * k - x, 26, 1, group(cat(kind, 0, 0, 1, night, k * 1.3), "hop", k * .3))
                                      for x in (0, lap) for k, kind in enumerate(("dinocat", "mikan", "yume", "mochi"))) + "</g>"
    clip = f'<clipPath id="f"><path d="{ppath(4, 4, W - 8, h * 4 - 8, 4, (3, 1, 1))}"/></clipPath>'
    body = f'<path d="{ppath(0, 0, W, h * 4, 4, (3, 1, 1))}" fill="{T["edge"]}"/><g clip-path="url(#f)">{at(0, 0, 4, s)}'
    body += ctext("thanks for visiting ~ see you again", W // 2, 54, 4, T["ink"], halo=T["halo"]) + "</g>"
    css = (".hop{animation:hop 1.2s steps(1) infinite}@keyframes hop{50%{transform:translateY(-1px)}}"
           f".walk{{animation:walk 24s steps({4 * lap}) -4s infinite}}"
           f"@keyframes walk{{from{{transform:none}}to{{transform:translateX({lap}px)}}}}")
    label = "Thanks for visiting, see you again. Four jelly cats walk home under " + ("paper lanterns" if night else "bunting")
    return svg(W, h * 4, body, label, css, ".walk{transform:translateX(40px)}", clip)


# ------------------------------------------------------------------
def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print(f"{name:26s} {len(content) / 1024:5.1f} KB")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for draw in (picnic, typing, player_card, inventory, jurassic, piscine, footer):
        for T in (DAY, NIGHT):
            save(f"{draw.__name__}_{'night' if T['night'] else 'day'}.svg", draw(T))
    for key, args in BUTTONS.items():
        save(f"button_{key}.svg", button(*args))
    save("hearts.svg", hearts())
