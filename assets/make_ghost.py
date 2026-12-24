#!/usr/bin/env python3
"""Draw the cat ghost pictures for the GitHub profile README.

Run:  python3 assets/make_ghost.py      (writes ghost_*.svg next to this script)

Soft pastels (pink, mint, sky, lavender, butter) and one mascot: a very flat cat ghost.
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
PLUM = "#5b4766"

DAY = dict(night=False, ink=PLUM, accent="#c4567f", edge="#c3aeea", back="#fff1f6", cloud="#ffcfe0", far="#e6dbff",
           stars=("#ffd873", "#b9a4f2", "#8fd6b4"), panel="#fffbfd", wall="#ffe0ea", halo="",
           tints=(("#ffe6ee", "#ffb9cf"), ("#e0f7ea", "#a5dfc1"), ("#e2f2ff", "#a9d3f5"), ("#fff5d1", "#f3d68a")),
           letter=("#f48bb0", "#ffb0ca", "#de6f98"), outline=WHITE, dot="#b79df0",
           planets=(("#cdbcf8", "#e2d7ff", "#b5a0ee", "#ffb3cb"), ("#a9dff0", "#cdeefa", "#86c9e2", ""), ("#ffd9a8", "#ffe9cb", "#f8c184", "")))
NIGHT = dict(night=True, ink="#fff0f6", accent="#ffb3cd", edge="#a893dc", back="#2b2542", cloud="#c79bc4", far="#6f61a3",
             stars=("#ffe08f", "#cdbbff", "#a5e6c8"), panel="#2a2440", wall="#4a3f70", halo="",
             tints=(("#4d3557", "#a86a90"), ("#2f4d57", "#64a591"), ("#33446e", "#7196cc"), ("#51464f", "#b59b66")),
             letter=("#ffb0ca", "#ffd3e1", "#ee8fb1"), outline="#2b2542", dot="#cdbbff",
             planets=(("#a48fe0", "#c3b2f2", "#836dc4", "#ffb3cd"), ("#7fc0da", "#a9dcec", "#5f9fc0", ""), ("#f0bd8c", "#ffd9b0", "#d39c6c", "")))

# ------------------------------------------------------------------ the cat ghost: a sleepy puddle with a tiny face
LOAF = ["..........#...............#...........",
        "........##o#.............#o#..........",
        ".......#oooo#...........#ooo#.........",
        ".......#ooooo#........##ooooo#........",
        ".......#oooooo########ooooooo#........",
        "......#oooooooooooooooooooooo#........",
        "......#ooooooooooooooooooooooo#.......",
        "....##ooooooooooooooooooooooooo##.....",
        "...#ooooooooooooooooooooooooooooo#....",
        "..#ooooooooooooooooooooooooooooooo#...",
        ".#ooooooooooooooooooooooooooooooooo#..",
        "#ooooooooooooooooooooooooooooooooooo#.",
        "#oooooooooooooooooooooooooooooooooooo#",
        "#oooooooooooooooooooooooooooooooooooo#",
        "#oooooooooooooooooooooooooooooooooooo#",
        "#oooooooooooooooooooooooooooooooooooo#",
        ".#oooooooooooooooooooooooooooooooooo#.",
        "..##################################.."]
CHEEK = [".lllll.", "lllllll", "lllllll", ".lllll."]
MOUTHS = {"calm": ["..##..", "##..##"], "smile": ["#..##..#", ".##..##."], "oh": [".##.", "#..#", ".##."]}
LINE = "#2b2d52"


def ghost(asleep, mood="calm", delay=0):
    cm = rows_cm(LOAF, {"#": LINE, "o": WHITE})
    for x in (5, 25):
        cm.update(rows_cm(CHEEK, {"l": "#ffbfd0"}, x, 11))
    wide = {(x + i, y): LINE for x in (12, 23) for i in (0, 1) for y in (9, 10)}
    shut = {(x + i, 10 - (i in (-1, 2))): LINE for x in (12, 23) for i in (-1, 0, 1, 2)}
    rows = MOUTHS[mood]
    mouth = at(18.5 - len(rows[0]) / 4, 9.5, .5, paths(rows_cm(rows, {"#": LINE})))
    eyes = paths(shut) if asleep else group(paths(wide), "eo", delay) + group(paths(shut), "ec", delay)
    return group(paths(cm) + mouth + eyes, "sl" if asleep else "br", delay)


# ------------------------------------------------------------------ scenery
def sparkle(x, y, r, col):
    """A thin four-pointed star, `r` cells long on every side."""
    cells = {(x + i, y) for i in range(-r, r + 1)} | {(x, y + i) for i in range(-r, r + 1)}
    middle = {(x + a, y + b) for a in (-1, 0, 1) for b in (-1, 0, 1)} if r > 2 else set()
    return dict.fromkeys(cells | middle, col)


def planet(x, y, r, tint, ringed=False):
    """A small flat planet: one colour, a lighter top, a darker band and maybe a ring."""
    base, light, dark, hoop = tint
    ball = ell(x, y, r, r)
    cm = {c: light if (c[0] + .5 - x) + (c[1] + .5 - y) < -r * .75 else dark if (c[0] + .5 - x) + (c[1] + .5 - y) > r * .8 else base
          for c in ball}
    if ringed:
        outer, inner = ell(x, y, r * 1.95, r * .62), ell(x, y, r * 1.95 - 1.3, r * .62 - 1)
        cm.update({c: hoop for c in outer - inner if c not in ball or c[1] >= y})
    return cm


def dust(T, spots):
    """Tiny one-cell stars in turning colours."""
    return {spot: T["stars"][k % 3] for k, spot in enumerate(spots)}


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
    lilac, blue, peach = T["planets"]
    s = paths({**dust(T, ((8, 5), (30, 3), (76, 4), (108, 6), (6, 38), (70, 50), (100, 44), (128, 38), (136, 51), (150, 20), (172, 4), (206, 30),
                          (34, 53), (152, 5))),
               **sparkle(160, 12, 3, T["stars"][0]), **sparkle(203, 7, 2, T["stars"][2]),
               **planet(186, 17, 7, lilac, True), **planet(135, 41, 3.5, blue), **planet(168.5, 28.5, 2.6, peach)}) + at(143, 40, 1.5, ghost(night))
    s = paths(clouds(w, h, 56, 13, T["far"], 5)) + s + paths(clouds(w, h, 61, 11, T["cloud"], -3))
    over = A.title("hi, i'm sidaporn", 40 + 264, 52, c, T)
    over += text("data scientist / data analyst", 44, 128, 3, T["ink"], True) + text("ai engineer", 44, 162, 3, T["accent"], True)
    return framed(T, h, c, s, over, "hi, i'm sidaporn. data scientist, data analyst, ai engineer. A cat ghost "
                  + ("sleeps" if night else "floats") + " above the clouds")


def footer(T):
    c, w, h, night = 4, 210, 50, T["night"]
    lilac, blue, peach = T["planets"]
    s = paths({**dust(T, ((8, 22), (30, 4), (44, 20), (58, 4), (84, 3), (128, 4), (150, 20), (156, 3), (196, 25), (205, 8), (3, 6))),
               **sparkle(40, 11, 2, T["stars"][0]), **sparkle(172, 7, 2, T["stars"][1]),
               **planet(20, 14, 5, peach), **planet(187, 15, 5, lilac, True), **planet(166.5, 21.5, 2.6, blue)})
    s += "".join(at(36 + 50 * k, 28, 1, ghost(night, mood, k * 1.3)) for k, mood in enumerate(("smile", "calm", "oh")))
    s = paths(clouds(w, h, 36, 13, T["far"], 5)) + s + paths(clouds(w, h, 41, 11, T["cloud"], -4))
    return framed(T, h, c, s, ctext("thanks for visiting", W // 2, 30, 4, T["ink"]),
                  "Thanks for visiting. Three cat ghosts " + ("sleep" if night else "float") + " above the clouds")


# ------------------------------------------------------------------ boxes
def box(h, T):
    return card(0, 0, W, h, T["panel"], T["edge"], 3, (3, 1, 1))


def typing(T):
    """The typing box of make_assets.py in the quiet colours."""
    t = dict(A.NIGHT if T["night"] else A.DAY, ink=T["ink"], edge=T["edge"], typing=T["panel"], ear=T["tints"][0][1])
    lines, A.LINES = A.LINES, LINES
    out = A.typing(t).replace(A.PINK, T["accent"])
    A.LINES = lines
    return out


LINES = ["data science student at kmitl", "i turn messy data into clear insights", "curious about ai, nlp and llms",
         "always learning"]
FACTS = [("name", "sidaporn j."), ("role", "data scientist"), ("school", "KMITL DSBA"), ("goal", "ai engineer")]
FOCUS = ["llm agents", "rag eval", "clustering", "dashboards"]


def tamagotchi(x, y, T):
    """The cat ghost lives in an egg-shaped toy with a keychain loop, a screen and three buttons. One cell is 4 px."""
    night = T["night"]
    shell, light, dark, line = ("#e9a3c0", "#f7c3d6", "#c983a6", "#8f5a80") if night else ("#ffc4d8", "#ffe1eb", "#f8a5c2", "#d9779c")
    glass, ground = ("#3b3463", "#5a4f8c") if night else ("#e6f8ee", "#bfe8d0")
    egg = ell(27, 34, 26, 27.5)
    loop = ell(27, 4.5, 4, 4) - ell(27, 4.5, 2, 2)
    cm = {**dict.fromkeys(ring(loop), line), **dict.fromkeys(loop, T["stars"][0])}
    cm.update({**dict.fromkeys(ring(egg), line), **dict.fromkeys(egg, shell)})
    cm.update(dict.fromkeys(egg - ell(25.6, 32.4, 26, 27.5), dark))
    cm.update(dict.fromkeys((ell(24, 31, 20.5, 22) - ell(25.4, 32.6, 20.5, 22)) & {(a, b) for a in range(22) for b in range(24)}, light))
    frame, window = ({(a + dx, b + dy) for a, b in A.tile(w, h)} for w, h, dx, dy in ((38, 30, 8, 17), (34, 26, 10, 19)))
    cm.update({**dict.fromkeys(ring(frame), line), **dict.fromkeys(frame, WHITE if not night else "#fbe3ee"), **dict.fromkeys(window, glass)})
    cm.update({c: ground for c in window if c[1] > 41})
    for k, bx in enumerate((17, 27, 37)):                                                   # three buttons
        knob = ell(bx, 54.5, 2.6, 2.6)
        cm.update({**dict.fromkeys(ring(knob), line), **dict.fromkeys(knob, T["planets"][(2, 1, 0)[k]][1])})
    s = at(x, y, 4, paths(cm))
    s += "".join(A.heart(x + 50 + 17 * k, y + 85, 2) for k in range(4))                      # how happy it is
    s += at(x + 32, y + 72, 4, paths({**sparkle(30, 5, 1, T["stars"][0]), **dust(T, ((23, 9), (5, 11), (33, 11)))}))
    pet = at(x + 51, y + 119, 3, ghost(night, "calm", .3))
    s += pet if night else f'<g class="pet">{pet}</g>'
    if night:
        z = {"#": T["stars"][1]}
        s += '<g class="zz">' + at(x + 143, y + 107, 3, paths(rows_cm(["####", "..#.", ".#..", "####"], z))) + "</g>"
    return s


def profile(T):
    h = 280
    body = box(h, T) + tamagotchi(18, 16, T)
    for i, (key, value) in enumerate(FACTS):
        body += text(key, 260, 30 + 40 * i, 4, T["accent"]) + text(value, 416, 30 + 40 * i, 4, T["ink"])
    body += text("focus", 260, 200, 4, T["accent"])
    for i, name in enumerate(FOCUS):
        x, y, wide = 416 + i % 2 * 192, 188 + i // 2 * 40, (184, 208)[i % 2]
        body += card(x, y, wide, 34, *T["tints"][i]) + ctext(name, x + wide // 2, y + 7, 3, T["ink"])
    css = (".pet{animation:pet 10s steps(1) infinite}@keyframes pet{0%,50%{transform:none}8%,42%{transform:translateX(-3px)}"
           "16%,34%{transform:translateX(-6px)}25%{transform:translateX(-9px)}58%,92%{transform:translateX(3px)}"
           "66%,84%{transform:translateX(6px)}75%{transform:translateX(9px)}}"
           ".zz{animation:zz 4s steps(1) infinite}@keyframes zz{50%{transform:translateY(-4px)}}")
    return svg(W, h, body, "Profile. A cat ghost " + ("sleeps" if T["night"] else "walks") + " in a pastel pocket pet toy. "
               + ". ".join(f"{k}: {v.strip('.')}" for k, v in FACTS) + ". focus: " + ", ".join(FOCUS), css)


def skills(T):
    x0, y0, sw, sh, dx, dy = 24, 68, 256, 44, 268, 52
    groups = {k: [i for i in v if i != "???"] for k, v in A.INVENTORY.items()}
    h = y0 + 7 * dy + 14
    body = box(h, T)
    for c, (name, items) in enumerate(groups.items()):
        x = x0 + c * dx
        body += at(x + 4, 27, 3, paths(sparkle(3, 3, 3, T["tints"][c][1]))) + text(name, x + 34, 28, 3, T["ink"], True)
        for r, item in enumerate(items):
            y = y0 + r * dy
            body += card(x, y, sw, sh, *T["tints"][c]) + A.place(A.ICONS[item](), x + 32, y + sh // 2, 2)
            body += text(item, x + 60, y + 12, 3, T["ink"], True)
    return svg(W, h, body, "Skills. " + ". ".join(f"{k}: {', '.join(v)}" for k, v in groups.items()))


def divider():
    pink, mint, sky, butter, lilac = "#ffa9c5", "#8fd6b4", "#92c8f2", "#f7cd6b", "#b9a4f2"
    cm = {**sparkle(140, 3, 3, lilac), **sparkle(128, 3, 1, pink), **sparkle(152, 3, 1, mint)}
    for k, x in enumerate((*range(80, 121, 8), *range(160, 201, 8))):
        cm.update({(x + i, 3): (pink, butter, mint, sky)[k % 4] for i in (0, 1)})
    return svg(W, 21, at(0, 0, 3, paths(cm)), "divider")


FACES = {"about": ("#ffe0ea", "#ffb3cb"), "projects": ("#fff3cb", "#f5d583"), "skills": ("#daf5e6", "#9fdcbd"),
         "contact": ("#dff0ff", "#a3cff4"), "linkedin": ("#dff0ff", "#a3cff4"), "email": ("#ffe0ea", "#ffb3cb"),
         "cv": ("#e9e0ff", "#bfa9f5")}


def button(key):
    label, icon, *_ = A.BUTTONS[key]
    return A.button(label, icon, *FACES[key]).replace(A.PL, PLUM)


DINO = ["............########..",
        "...........#llllllll#.",
        "..........#oooooooooo#",
        "..........#oooooooooo#",
        "..........#oooooooooo#",
        "..........#occoooocco#",
        "........p.#oooooooooo#",
        ".......pp##ooooooooo#.",
        ".##...p..#oooooo####..",
        "#oo#.pp##looooo#......",
        "#ooo####lloooooo#.....",
        ".#oolllllooooooo#.....",
        ".#oooooooooosooo#.....",
        "..#ooosooooooooo#.....",
        "...#ooooowwwoooo#.....",
        "....#oooowwwoooo#.....",
        "....#ooo####ooo#......",
        "....#ooo#..#ooo#......",
        "....#####..#####......"]


def icon_dino():
    """A little long-neck for the fossil project, in the same frame as the original project icons."""
    cm = rows_cm(DINO, {"#": "#379b72", "o": "#b4edd0", "l": "#dcf9ea", "s": "#8fdab6", "w": "#f4fff9", "p": "#ff8fb1",
                        "c": "#ff9fc0"})
    eye = "#1f5a43"
    wide = {(x, y): eye for x in (13, 18) for y in (3, 4)}
    shut = {(x + i, 4): eye for x in (13, 18) for i in (-1, 0, 1)}
    body = card(4, 4, 112, 112, "#ffc9da", "#4a3448", 4, (2, 1)) + at(16, 22, 4, A.alive(cm, {}, wide, shut, False, 1, 8, 10))
    return svg(120, 120, body, "long-neck dinosaur icon")


SNAKE = [".......####..........###........",
         ".....###ooo##.....###ooo###.....",
         "...##oooooooo##.##ooooooooo#....",
         "..##ooooooooooo##ooooooooooo#...",
         "..#oooooooooooooooooooooooooo#..",
         ".#ooooggggggoooooooogggggoooo##.",
         ".#oooggg##gggooooogggg#gggoooo#.",
         "#oooogg#..##ggoooggg##.##ggooo#.",
         "#ooogg#.....#gggggg#....#ggooo#.",
         "#ooogg#......#ggg##......#goooo#",
         "#ooogg#.......####.......#goooo#",
         "#ooogg#.........######...#goooo#",
         "#ooogg#........#hhhhhh#.#ggoooo#",
         "#oooogg#......#hhhhhhhh##ggooo#.",
         "##ooogg#.....#hhhhhhhhhh#goooo#.",
         ".#oooogg#...#hhhhhhhhhhh#gooo##.",
         ".#oooogg#...#hhhhhhhccch#oooo#..",
         "..#oooogg#..#hhhhhhhccc#oooo#...",
         "..##oooogg#..#hhhhhhhh#ooooo#...",
         "...#ooooggg#..########ooooo#....",
         "....#ooooggg#...##oooooooo#.....",
         ".....#oooogg##...##oooooo#......",
         ".....##oooogg##...##ooo##.......",
         "......##oooogg#.....####........",
         ".......##oooogg#................",
         "........##oooogg#########.......",
         ".........#ooooggggggggggg##.....",
         "..........#oooogggooooooogg##...",
         "...........#oooooooooooooooog#..",
         "............#oooooooo#####ooog#.",
         ".............##ooo####....#####.",
         "...............###.............."]


def icon_snake():
    """A pink python curled into a heart, in the same frame as the other project icon. It blinks and flicks its tongue."""
    line, eye = "#b8456c", "#4a2438"
    cm = rows_cm(SNAKE, {"#": line, "o": "#ff9fbd", "g": "#a5e0b4", "h": "#ffd9e4", "c": "#ff6f9b"})
    wide = {(x, y): eye for x in (17, 18) for y in (13, 14, 15)}
    wide[(17, 13)] = WHITE
    shut = {(x, 14): eye for x in (16, 17, 18, 19)}
    tongue = dict.fromkeys([(11, 16), (10, 16), (9, 15), (9, 17)], "#d92b5f")
    snake = paths(cm) + group(paths(tongue), "fl") + group(paths(wide), "eo", 3) + group(paths(shut), "ec", 3)
    body = card(4, 4, 112, 112, "#fff4c7", "#4a3448", 4, (2, 1)) + at(12, 12, 3, snake)
    return svg(120, 120, body, "snake curled into a heart")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for draw in (banner, typing, profile, skills, footer):
        for T in (DAY, NIGHT):
            A.OUT = OUT
            A.save(f"ghost_{draw.__name__}_{'night' if T['night'] else 'day'}.svg", draw(T))
    A.save("ghost_divider.svg", divider())
    A.save("ghost_icon_dino.svg", icon_dino())
    A.save("ghost_icon_snake.svg", icon_snake())
    for key in A.BUTTONS:
        A.save(f"ghost_button_{key}.svg", button(key))
