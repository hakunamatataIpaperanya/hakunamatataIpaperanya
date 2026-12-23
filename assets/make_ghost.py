#!/usr/bin/env python3
"""Draw the cat ghost pictures for the GitHub profile README.

Run:  python3 assets/make_ghost.py      (writes ghost_*.svg next to this script)

One calm colour family (white, lavender, dusk purple) and one mascot: a cat under a bedsheet.
The pixel font, the boxes and the skill icons come from make_assets.py.
By day the ghosts are awake, by night they sleep.
"""
import math
import os
import sys

import make_assets as A
from make_assets import WHITE, at, card, ctext, ell, group, paths, ppath, ring, rows_cells, rows_cm, svg, text, tw

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
W = 840
DUSK, LILAC, MIST = "#4d4f7c", "#8587b8", "#c5c7e6"

DAY = dict(night=False, ink="#3c3e63", accent="#6a6ca3", edge=DUSK, back="#f1eff9", cloud="#c5c7e6", far="#dddcf0",
           star="#a5a7d3", panel="#fbfaff", chip="#ecebf7", line="#b9bbdd", wall="#dddcf0", halo="",
           letter=("#6a6ca3", "#8b8dc2", DUSK), outline=WHITE, dot="#a5a7d3")
NIGHT = dict(night=True, ink="#f3effa", accent="#b3b5e4", edge="#7678a8", back="#1f1f2c", cloud="#6d6f9c", far="#3a3b56",
             star="#8587b8", panel="#232433", chip="#30314a", line="#555780", wall="#3a3b56", halo="",
             letter=("#f3effa", WHITE, "#b9bbdd"), outline="#1f1f2c", dot="#a5a7d3")

# ------------------------------------------------------------------ the cat ghost, on a grid of 36 x 30 cells
SHEET = {(x, y) for y in range(4, 24) for x in range(36) if abs(x + .5 - 18) <= 8.4 + ((y - 4) / 19) ** 2.4 * 4.8}
SHEET -= {(x, y) for x in range(15, 21) for y in (4,)}
SHEET = SHEET.union(ell(12.5, 5, 4.2, 5), ell(23.5, 5, 4.2, 5),                           # round ears, then the wavy hem
                    ell(5.6, 21.4, 3.8, 3.4), ell(30.4, 21.4, 3.8, 3.4),
                    ell(10.5, 23.4, 4, 3.6), ell(18, 24.2, 4.4, 3.8), ell(25.5, 23.4, 4, 3.6))
TAIL = ell(32.6, 14.6, 1.7, 1.7) | {(x, y) for y in range(15, 21) for x in (32, 33)}      # peeks out from behind
MOUTHS = {"smile": ["#..##..#", ".##..##."], "oh": [".##.", "####", "####", ".##."], "pout": [".##.", "#..#"]}


def ghost(asleep, mood="smile", delay=0):
    ink, blush = "#5f6199", "#f3d9ec"
    tail = {**dict.fromkeys(ring(TAIL), LILAC), **dict.fromkeys(TAIL, "#e3e2f3")}
    cm = {**dict.fromkeys(ring(SHEET), LILAC), **dict.fromkeys(SHEET, WHITE)}
    low = {x: max(y for a, y in SHEET if a == x) for x, _ in SHEET}
    cm.update({(x, y): "#e3e2f3" for x, y in SHEET if y > low[x] - 2})                    # folds along the hem
    cm.update(dict.fromkeys([(12, 2), (11, 3), (12, 3), (13, 3), (23, 2), (22, 3), (23, 3), (24, 3)], "#e7dff2"))
    for x in (7, 24):
        cm.update(dict.fromkeys({(x + a, 15 + b) for a, b in rows_cells([".###.", "#####", "#####", ".###."])}, blush))
    shut = {(x + i, 14): ink for x in (13, 22) for i in (-1, 0, 1)}
    wide = {(x + i, y): ink for x in (12, 22) for i in (0, 1) for y in (13, 14)}
    rows = MOUTHS["smile" if asleep else mood]
    mouth = at(18 - len(rows[0]) / 4, 16.5, .5, paths(rows_cm(rows, {"#": ink})))
    eyes = paths(shut) if asleep else group(paths(wide), "eo", delay) + group(paths(shut), "ec", delay)
    return group(paths(tail) + paths(cm) + mouth + eyes, "sl" if asleep else "br", delay)


# ------------------------------------------------------------------ scenery
def sparkle(x, y, r, col):
    """A thin four-pointed star, `r` cells long on every side."""
    cells = {(x + i, y) for i in range(-r, r + 1)} | {(x, y + i) for i in range(-r, r + 1)}
    middle = {(x + a, y + b) for a in (-1, 0, 1) for b in (-1, 0, 1)} if r > 2 else set()
    return dict.fromkeys(cells | middle, col)


def clouds(w, h, y, r, col, shift=0):
    """A scalloped bank of cloud from row `y` down."""
    cells = {(x, b) for x in range(w) for b in range(y + 4, h)}
    for x in range(shift, w + r, 2 * r - 2):
        cells |= {c for c in ell(x, y + r * .7, r, r * .7) if 0 <= c[0] < w and c[1] < h}
    return dict.fromkeys(cells, col)


def framed(T, h, c, scene, over, label, css="", still=""):
    clip = f'<clipPath id="b"><path d="{ppath(0, 0, W, h * c, c, (3, 1, 1))}"/></clipPath>'
    body = A.rect(0, 0, W, h * c, T["back"]) + at(0, 0, c, scene) + over
    return svg(W, h * c, f'<g clip-path="url(#b)">{body}</g>', label, css, still, clip)


def banner(T):
    c, w, h, night = 4, 210, 72, T["night"]
    s = paths({**sparkle(138, 40, 3, T["star"]), **sparkle(145, 34, 1, T["star"]), **sparkle(202, 9, 3, T["star"]),
               **sparkle(5, 48, 2, T["star"])})
    s += paths(clouds(w, h, 55, 13, T["far"], 4)) + paths(clouds(w, h, 62, 11, T["cloud"], -3))
    s = s + at(148, 16, 1.5, ghost(night, "smile"))
    over = A.title("hi, i'm sidaporn", 40 + 264, 52, c, T)
    over += text("data scientist / data analyst", 44, 128, 3, T["ink"], True) + text("ai engineer", 44, 162, 3, T["accent"], True)
    return framed(T, h, c, s, over, "hi, i'm sidaporn. data scientist, data analyst, ai engineer. A cat ghost "
                  + ("sleeps" if night else "floats") + " above the clouds")


def footer(T):
    c, w, h, night = 4, 210, 50, T["night"]
    s = paths({**sparkle(12, 9, 3, T["star"]), **sparkle(20, 17, 1, T["star"]), **sparkle(197, 9, 3, T["star"]),
               **sparkle(189, 17, 1, T["star"])})
    s += paths(clouds(w, h, 36, 12, T["far"], 5))
    for k, mood in enumerate(("pout", "smile", "oh")):
        s += at(50 + 37 * k, 18, 1, ghost(night, mood, k * 1.3))
    s += paths(clouds(w, h, 43, 11, T["cloud"], -4))
    return framed(T, h, c, s, ctext("thanks for visiting", W // 2, 30, 4, T["ink"]),
                  "Thanks for visiting. Three cat ghosts " + ("sleep" if night else "float") + " above the clouds")


# ------------------------------------------------------------------ boxes
def box(h, T):
    return card(0, 0, W, h, T["panel"], T["edge"], 3, (3, 1, 1))


def typing(T):
    """The typing box of make_assets.py in the quiet colours."""
    t = dict(A.NIGHT if T["night"] else A.DAY, ink=T["ink"], edge=T["edge"], typing=T["panel"], ear=T["line"])
    lines, A.LINES = A.LINES, LINES
    out = A.typing(t).replace(A.PINK, T["accent"])
    A.LINES = lines
    return out


LINES = ["data science student at kmitl", "i turn messy data into clear insights", "curious about ai, nlp and llms",
         "always learning"]
FACTS = [("name", "sidaporn j."), ("role", "data scientist"), ("school", "KMITL DSBA"), ("goal", "ai engineer")]
FOCUS = ["llm agents", "rag eval", "clustering", "dashboards"]


def profile(T):
    h = 280
    body = box(h, T) + card(24, 24, 208, 232, T["wall"], T["edge"], 4)
    body += at(28, 28, 4, paths({**sparkle(7, 8, 3, T["star"]), **sparkle(43, 12, 2, T["star"])}))
    body += at(38, 70, 5, ghost(T["night"], "smile", .3))
    for i, (key, value) in enumerate(FACTS):
        body += text(key, 260, 30 + 40 * i, 4, T["accent"]) + text(value, 416, 30 + 40 * i, 4, T["ink"])
    body += text("focus", 260, 200, 4, T["accent"])
    for i, name in enumerate(FOCUS):
        x, y, wide = 416 + i % 2 * 192, 188 + i // 2 * 40, (184, 208)[i % 2]
        body += card(x, y, wide, 34, T["chip"], T["line"]) + ctext(name, x + wide // 2, y + 7, 3, T["ink"])
    return svg(W, h, body, "Profile. " + ". ".join(f"{k}: {v.strip('.')}" for k, v in FACTS) + ". focus: " + ", ".join(FOCUS))


def skills(T):
    x0, y0, sw, sh, dx, dy = 24, 68, 256, 44, 268, 52
    groups = {k: [i for i in v if i != "???"] for k, v in A.INVENTORY.items()}
    h = y0 + 7 * dy + 14
    body = box(h, T)
    for c, (name, items) in enumerate(groups.items()):
        x = x0 + c * dx
        body += at(x + 4, 27, 3, paths(sparkle(3, 3, 3, T["accent"]))) + text(name, x + 34, 28, 3, T["accent"], True)
        for r, item in enumerate(items):
            y = y0 + r * dy
            body += card(x, y, sw, sh, T["chip"], T["line"]) + A.place(A.ICONS[item](), x + 32, y + sh // 2, 2)
            body += text(item, x + 60, y + 12, 3, T["ink"], True)
    return svg(W, h, body, "Skills. " + ". ".join(f"{k}: {', '.join(v)}" for k, v in groups.items()))


def divider():
    cm = {**sparkle(140, 3, 3, LILAC), **sparkle(128, 3, 1, LILAC), **sparkle(152, 3, 1, LILAC)}
    cm.update({(x, 3): MIST for a, b in ((60, 120), (161, 221)) for x in range(a, b, 2)})
    return svg(W, 21, at(0, 0, 3, paths(cm)), "divider")


def button(key):
    label, icon, *_ = A.BUTTONS[key]
    main = key == "cv"                                            # the CV is the one to press
    face, lip = ("#d3d4ee", LILAC) if main else ("#f6f5fc", MIST)
    return A.button(label, icon, face, lip).replace(A.PL, DUSK).replace(A.PINK_D, LILAC)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for draw in (banner, typing, profile, skills, footer):
        for T in (DAY, NIGHT):
            A.OUT = OUT
            A.save(f"ghost_{draw.__name__}_{'night' if T['night'] else 'day'}.svg", draw(T))
    A.save("ghost_divider.svg", divider())
    for key in A.BUTTONS:
        A.save(f"ghost_button_{key}.svg", button(key))
