#!/usr/bin/env python3
"""Draws one copper line through three materials: printed plastic, porcelain with copper inside, a soft weave.

    python3 tools/materials.py       writes art/signals-*.svg, art/materials-*.svg and art/form-*.svg (light and dark)

It is one drawing, cut into three tiles: side by side on a wide screen the line runs through all of them, on a phone the
tiles stand below each other and the line goes on like a line of text. It is drawn after the figure of "From Plastic to
Porcelain and Beyond" (UIST 2026 Doctoral Symposium). Nothing in it depends on numbers from outside, so it only has to
run again when the drawing itself changes.
"""
import math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 846, 262
TILES = (("signals", 0), ("materials", 282), ("form", 564))      # name, and where it is cut out; each is 282 wide
TILT = .45                              # how far we look down on the things: 0 is from the side, 1 is from above
DROP = math.sqrt(1 - TILT * TILT)
LOOP = 11.0                             # seconds from one signal to the next
SPEED = 270.0                           # how fast it travels, in pixels a second
DASH = 46                               # how long it is
WAVE = 5.5                              # seconds for one wave through the weave

THEMES = {
    "light": dict(ink="#1f2328", soft="#59636e", edge="#1f2328", copper="#b05f2a", hot="#ff9440", clay=("#f1ebdf", "#ffffff", "#dfd6c5"),
                  side="#ebe4d6", inside=("#f1ebdf", "#cfc5b1"), line=.62),
    "dark": dict(ink="#f0f6fc", soft="#9198a1", edge="#1a1d21", copper="#c2682e", hot="#ffa257", clay=("#dcd5c8", "#f4efe6", "#bfb5a3"),
                 side="#cfc7b8", inside=("#cdc5b6", "#857b6b"), line=.72),
}


# ---- small helpers ----
def num(v):
    s = "%.1f" % v
    return "0" if s == "-0.0" else s[:-2] if s.endswith(".0") else s


def path(points, close=False):
    return "M" + "L".join("%s %s" % (num(x), num(y)) for x, y in points) + ("Z" if close else "")


def length(points):
    return sum(math.dist(a, b) for a, b in zip(points, points[1:]))


def bend(a, b, c, d, n=26):
    """A soft curve from a to d, pulled towards b and c."""
    out = []
    for i in range(n + 1):
        t = i / n
        k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        out.append(tuple(sum(w * p[q] for w, p in zip(k, (a, b, c, d))) for q in (0, 1)))
    return out


class Place:
    """A spot on the table, and the angle at which a thing stands there. at() says where a point of it is in the picture."""
    def __init__(self, x, y, turn=0.0):
        self.x, self.y, self.c, self.s = x, y, math.cos(math.radians(turn)), math.sin(math.radians(turn))

    def at(self, x, y, z=0.0):
        return self.x + x * self.c - y * self.s, self.y + (x * self.s + y * self.c) * TILT - z * DROP


def ellipse(p, r, z):
    x, y = p.at(0, 0, z)
    return "M%s %sa%s %s 0 1 0 %s 0a%s %s 0 1 0 %s 0Z" % (
        num(x - r), num(y), num(r), num(r * TILT), num(2 * r), num(r), num(r * TILT), num(-2 * r))


def slab(p, w, d, z0, z1, step=3.0):
    """A printed plate: its two visible sides with their layers, then its top."""
    c = [(-w, -d), (w, -d), (w, d), (-w, d)]
    side = lines = ""
    for (ax, ay), (bx, by) in zip(c, c[1:] + c[:1]):
        nx, ny = by - ay, ax - bx
        if nx * p.s + ny * p.c <= 0:                                # this side faces away
            continue
        side += path([p.at(ax, ay, z0), p.at(bx, by, z0), p.at(bx, by, z1), p.at(ax, ay, z1)], True)
        for k in range(1, int(round((z1 - z0) / step))):
            lines += path([p.at(ax, ay, z0 + k * step), p.at(bx, by, z0 + k * step)])
    return '<path class="side" d="%s"/><path class="top" d="%s"/><path class="fine" d="%s"/>' % (
        side, path([p.at(x, y, z1) for x, y in c], True), lines)


# ---- the things ----
def resistor(o, p, r=50, thick=12):
    """A round printed plate with a long conductive track on it. Returns the track, from its rim to its middle."""
    for k in range(5):
        o.append('<path class="clay" d="%s"/>' % ellipse(p, r, k * thick / 4))
    n = 36 * 4
    return [p.at(-r, 0, thick)] + [p.at(q * math.cos(a), q * math.sin(a), thick) for q, a in
                                   ((r - 7 - (r - 15) * i / n, math.pi + 2 * math.pi * i / 36) for i in range(n + 1))]


def cup_radius(z, high):
    q = z / high
    return 37 + 14 * math.sin(q * math.pi / 2) ** .9 + 1.5 * math.sin(q * 2 * math.pi)


def cup(o, p, high=104, step=3.6, thick=6):
    """A porcelain cup, layer by layer. Where one can look inside, the inner wall is drawn first."""
    n = int(high / step)
    r = [cup_radius(i * step, high) for i in range(n + 1)]
    for i in range(n + 1):
        z, up = i * step, min(n, i + 1)
        if i < n - 16:
            o.append('<path class="clay" d="%s"/>' % ellipse(p, r[i], z))
            continue
        (x, y), (_, y2) = p.at(0, 0, z), p.at(0, 0, up * step)
        inner, near = ellipse(p, r[i] - thick, z), "M%s %sA%s %s 0 0 0 %s %s" % tuple(num(v) for v in (x - r[i], y, r[i], r[i] * TILT, x + r[i], y))
        if i == n:
            o.append('<path class="rim" fill-rule="evenodd" d="%s%s"/>' % (ellipse(p, r[i], z), inner))
            continue
        o.append('<path class="inside" fill-rule="evenodd" d="%s%s"/><path class="fine" d="%s"/>' % (inner, ellipse(p, r[up] - thick, up * step), inner))
        o.append('<path class="wall" d="%sL%s %sA%s %s 0 0 1 %s %sZ"/><path class="fine" d="%s%s"/>' % ((near,) + tuple(num(v) for v in (
            x + r[up], y2, r[up], r[up] * TILT, x - r[up], y2)) + (near, path([(x - r[i], y), (x - r[up], y2)]) + path([(x + r[i], y), (x + r[up], y2)]))))


def heater(p, high=104):
    """The copper track in the wall of the cup, from its foot on the left to its foot on the right."""
    def on(a, z):
        r, a = cup_radius(z, high) + .6, math.radians(a)
        return p.at(r * math.cos(a), r * math.sin(a), z)
    out, rows = [on(170, 0), on(166, 8), on(163, 22)], ((25, 160, 44), (46, 44, 146), (67, 146, 12))
    for z, a, b in rows:
        out += [on(a + (b - a) * i / 16, z) for i in range(17)]
    return out + [on(9, 62), on(9, 8), on(8, 0)]


class Weave:
    """Strips over and under each other, in a sheet that is held at its left and right and moves in between."""
    n, half, pitch, wide, tail = 7, 76, 2 / 7, .80 * 2 / 7, .14

    def __init__(self, p):
        self.p = p

    def at(self, u, v, t):
        held = math.cos(min(1.0, abs(u) / 1.14) * math.pi / 2) ** .8
        z = held * (9.5 * math.sin(2 * math.pi * t + 2.1 * u + 1.1 * v) + 4.5 * math.sin(2 * math.pi * t + 1.5 * v - 2.2 * u + 1.3))
        return self.p.at(self.half * u, self.half * v, 24 + z)

    def pieces(self, along, k):
        """The visible pieces of strip k, as intervals along it."""
        ends, at = [-1 - self.tail], []
        for j in range(self.n):
            over = (k + j) % 2 == 0 if along == "v" else (k + j) % 2 == 1
            if not over:
                c = -1 + self.pitch * (j + .5)
                ends += [c - self.wide / 2, c + self.wide / 2]
        ends.append(1 + self.tail)
        return list(zip(ends[::2], ends[1::2]))

    def piece(self, along, k, a, b, t):
        c, h, m = -1 + self.pitch * (k + .5), self.wide / 2, (a + b) / 2
        corners = [(a, c - h), (m, c - h), (b, c - h), (b, c + h), (m, c + h), (a, c + h)]
        return path([self.at(*(q if along == "u" else q[::-1]), t) for q in corners], True)

    def strips(self, copper, t):
        out = ""
        for along in "uv":
            for k in range(self.n):
                if (k % 2 == 1 if along == "v" else k == 3) == copper:
                    out += "".join(self.piece(along, k, a, b, t) for a, b in self.pieces(along, k))
        return out


def moving(cls, shape, seconds, frames=10, extra=""):
    """A shape that changes with time, drawn at a few moments; the browser fills in between."""
    ds = [shape(i / frames) for i in range(frames)]
    return '<path class="%s" %sd="%s"><animate attributeName="d" dur="%gs" repeatCount="indefinite" values="%s"/></path>' % (
        cls, extra, ds[0], seconds, ";".join(ds + ds[:1]))


# ---- the picture ----
def draw(theme):
    t, css = THEMES[theme], []
    R, C, K, S = Place(82, 128), Place(224, 130, -12), Place(423, 168), Place(706, 124, 20)
    weave = Weave(S)

    # things at the back first
    back, front = [], []
    track = resistor(back, R)
    back.append(slab(C, 42, 30, 0, 6))
    cup(front, K)

    # the one copper line, in the order in which the signal runs
    lift = 19
    lever = [R.at(0, 0, lift), R.at(64, 0, lift)]
    into_flap, off_flap = C.at(-42, 4, 4), C.at(42, 0, 19)
    warm = heater(K)
    left, right = weave.at(-1 - weave.tail, 0, 0), weave.at(1 + weave.tail, 0, 0)
    runs = [
        [(8, track[0][1])] + track,
        lever + bend(lever[1], (lever[1][0] + 46, lever[1][1] - 4), (into_flap[0] - 52, into_flap[1] + 4), into_flap)[1:],
        bend(off_flap, (off_flap[0] + 58, off_flap[1] - 4), (warm[0][0] - 74, warm[0][1] + 26), warm[0]),
        warm,
        bend(warm[-1], (warm[-1][0] + 66, warm[-1][1] + 30), (left[0] - 66, left[1] + 6), left),
        bend(right, (right[0] + 18, right[1] - 4), (W - 22, right[1]), (W - 8, right[1]), 10),
    ]
    sheet = math.dist(left, right)
    start, when = .5, []
    for i, r in enumerate(runs):
        when.append(start)
        start += length(r) / SPEED
        if i == 1:
            start += .25                                             # across the gap between the plates
        if i == 4:
            start += sheet / SPEED
    at_flap, at_cup, at_sheet = when[2] - .25, when[3], when[5] - sheet / SPEED
    cool = when[3] + length(runs[3]) / SPEED

    def pc(seconds):
        return "%.2f%%" % (100 * seconds / LOOP)

    for i, r in enumerate(runs):
        gone = when[i] + (length(r) + DASH) / SPEED
        css.append("@keyframes r%d{0%%,%s{stroke-dashoffset:%d}%s,to{stroke-dashoffset:%s}}.r%d{animation:r%d %gs linear infinite}"
                   % (i, pc(when[i]), DASH, pc(gone), num(-length(r) - 2), i, i, LOOP))
    css += [
        "@keyframes press{0%%,%s{transform:rotate(5deg)}%s,%s{transform:rotate(-2deg)}%s,to{transform:rotate(5deg)}}" % (pc(at_flap - .35), pc(at_flap), pc(at_flap + .3), pc(at_flap + .9)),
        "@keyframes warm{0%%,%s{opacity:0}%s,%s{opacity:1}%s,to{opacity:0}}" % (pc(at_cup + .5), pc(cool), pc(cool + 1.6), pc(cool + 4.2)),
        "@keyframes heat{0%%,%s{opacity:0;transform:translateY(8px)}%s{opacity:.85}%s,to{opacity:0;transform:translateY(-10px)}}" % (pc(cool - .3), pc(cool + 1.2), pc(cool + 4)),
        ".press{animation:press %gs ease-in-out infinite}.warm{animation:warm %gs linear infinite}.heat{animation:heat %gs ease-out infinite}" % (LOOP, LOOP, LOOP),
        "@keyframes lit{0%%,%s{opacity:0}%s{opacity:1}%s,to{opacity:0}}" % (pc(at_sheet), pc(at_sheet + .12), pc(at_sheet + 2.2)),
        "@keyframes spread{0%%,%s{opacity:0;transform:scale(.2)}%s{opacity:1}%s,to{opacity:0;transform:scale(1)}}" % (pc(at_sheet + .5), pc(at_sheet + .6), pc(at_sheet + 2.2)),
        ".lit{animation:lit %gs linear infinite}.spread{animation:spread %gs ease-out infinite}" % (LOOP, LOOP),
    ]

    head = ("<style>"
            ".clay,.top,.rim{fill:url(#clay)}.side{fill:%(side)s}.wall{fill:url(#clay);stroke:none}.inside{fill:url(#in);stroke:none}"
            ".clay,.top,.side,.fine,.rim,.strip{stroke:%(edge)s;stroke-opacity:%(line)s;stroke-width:.75;stroke-linejoin:round}.fine{fill:none}"
            ".plate{fill:%(copper)s;stroke:none}.strip{fill:url(#clay)}.cu{fill:%(copper)s}"
            ".c,.p,.g{fill:none;stroke-linecap:round;stroke-linejoin:round}.c{stroke:%(copper)s;stroke-width:2.6}"
            ".p{stroke:%(hot)s;stroke-width:3.4}.g{stroke:%(hot)s;stroke-width:9;stroke-opacity:.28}"
            ".p,.g{stroke-dasharray:%(dash)d 4000;stroke-dashoffset:%(dash)d}.end{fill:%(copper)s}"
            ".warm{fill:none;stroke:%(hot)s;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round;opacity:0}.heat{fill:none;stroke:%(hot)s;stroke-width:2;stroke-linecap:round;opacity:0}"
            ".press{transform:rotate(5deg)}.lit{fill:%(hot)s;opacity:0}.spread{fill:none;stroke:%(hot)s;stroke-width:2.2;opacity:0;transform-box:fill-box;transform-origin:center}"
            "text{font:13px -apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;fill:%(soft)s;text-anchor:middle}"
            ".h{font-weight:600;fill:%(ink)s}.still{display:none}" % dict(t, dash=DASH))
    foot = ("@media (prefers-reduced-motion:reduce){.p,.g,.press,.warm,.heat,.lit,.spread{animation:none}.moves{display:none}.still{display:inline}}</style>")
    (_, y0), (_, y1) = K.at(0, -50, 104), K.at(0, 50, 104)
    paint = ('<linearGradient id="clay"><stop stop-color="%s"/><stop offset=".3" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % t["clay"]
             + '<linearGradient id="in" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="%s" y2="%s"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % ((num(y0), num(y1)) + t["inside"]))

    def run(i):
        return '<use href="#l%d" class="c"/><use href="#l%d" class="g r%d"/><use href="#l%d" class="p r%d"/>' % ((i,) * 5)

    def end(x, y):
        return '<circle class="end" cx="%s" cy="%s" r="3.6"/>' % (num(x), num(y))

    # the plastic: the line comes in, goes round the resistor, over its bar, and across the flap
    plastic = back + [
        run(0), end(*runs[0][0]),
        '<path class="plate" d="%s"/>' % path([C.at(x, y, 6) for x, y in ((-36, -24), (36, -24), (36, 24), (-36, 24))], True),
        slab(Place(*R.at(30, 0, 13), 0), 34, 5.5, 0, 5, 5), run(1),
        # the flap is hinged on the right, where the line leaves it
        '<g class="press" style="transform-origin:%spx %spx">%s</g>' % (num(off_flap[0]), num(off_flap[1]), slab(C, 42, 30, 16, 22)),
        run(2)]

    # the porcelain: the line climbs through the wall of the cup and warms it
    steam = K.at(0, 0, 104)[1] - 30
    porcelain = [run(2)] + front + [run(3), '<use href="#l3" class="warm"/>'] + [
        '<path class="heat" d="M%s %sq-7 -7 0 -14t0 -14"/>' % (num(K.x + dx), num(steam)) for dx in (-20, 0, 20)] + [run(4)]

    # the weave: the line becomes one of its strips
    lit = []
    for along in "uv":
        for a, b in weave.pieces(along, 3):
            wait = ((a + b) / 2 + 1) / 2 * sheet / SPEED if along == "u" else .5 * sheet / SPEED + abs(a + b) / 2 * .5
            lit.append(moving("lit", lambda q, a=a, b=b, along=along: weave.piece(along, 3, a, b, q), WAVE, extra='style="animation-delay:%.2fs" ' % wait))
    x, y = weave.at(0, 0, 0)
    soft = [run(4), '<g class="moves">', moving("strip", lambda q: weave.strips(False, q), WAVE), moving("strip cu", lambda q: weave.strips(True, q), WAVE)] + lit + [
        '</g><g class="still"><path class="strip" d="%s"/><path class="strip cu" d="%s"/></g>' % (weave.strips(False, .1), weave.strips(True, .1))] + [
        '<ellipse class="spread" style="animation-delay:%gs" cx="%s" cy="%s" rx="%d" ry="%s"/>' % (k * .22, num(x), num(y), r, num(r * TILT * 1.25)) for k, r in enumerate((20, 38))] + [
        run(5), end(*runs[5][-1])]

    out = {}
    for (name, cut), body, used, title, where, what in (
            (TILES[0], plastic, (0, 1, 2), "Signals", "in 3D-printed plastic", "A round resistor and a capacitor flap in printed plastic, on one copper line"),
            (TILES[1], porcelain, (2, 3, 4), "Materials and process", "in porcelain with copper inside", "The copper line runs through the wall of a porcelain cup and warms it"),
            (TILES[2], soft, (4, 5), "Form", "in soft woven strips", "The copper line becomes one strip of a soft woven sheet")):
        keep = [c for c in css if not c.startswith("@keyframes r") or int(c[12]) in used]
        out[name] = "\n".join(
            ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="%d 0 282 %d" width="282" height="%d" role="img" aria-label="%s">' % (cut, H, H, what),
             head + "".join(keep) + foot,
             "<defs>" + paint + "".join('<path id="l%d" d="%s"/>' % (i, path(runs[i])) for i in used) + "</defs>"] + body +
            ['<text class="h" x="%d" y="226">%s</text><text x="%d" y="244">%s</text>' % (cut + 141, title, cut + 141, where), "</svg>"])
    return out


if __name__ == "__main__":
    for theme in THEMES:
        for tile, text in draw(theme).items():
            name = os.path.join(ROOT, "art", "%s-%s.svg" % (tile, theme))
            with open(name, "w", encoding="utf-8") as f:
                f.write(text)
            print(os.path.relpath(name, ROOT), os.path.getsize(name) // 1024, "KB")
