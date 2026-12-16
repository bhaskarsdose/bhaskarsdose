#!/usr/bin/env python3
"""Prints a GitHub contribution history as a clay vase.

Each layer is one month: the first month of the account is the foot, this month is the rim. The vase is wide where
the months were busy. Copper marks the days with contributions: going once round a layer is going through the days of
its month. This month's layer is only laid as far as today, and the nozzle waits there for tomorrow.

    python3 tools/vase.py            fetch the numbers, draw art/vase-light.svg and art/vase-dark.svg, and bring the
                                     sentence with the numbers in README.md up to date
    python3 tools/vase.py --offline  the same from the numbers saved last time (tools/contributions.json)

No packages are needed. On GitHub it runs every morning (.github/workflows/vase.yml).
"""
import calendar, datetime as dt, json, math, os, re, sys, time, urllib.request

USER = "bhaskarsdose"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAVED = os.path.join(ROOT, "tools", "contributions.json")

# ---- the form of the vase ----
WIDTH, HEIGHT = 392, 536         # the picture, in pixels
AXIS = 196                       # the middle of the vase
FOOT = 506                       # where the lowest layer stands
TALL = 420                       # height of the whole vase; the layers share it, however many there are
TILT = 0.27                      # how far we look down on it: 0 is from the side, 1 is from above
NARROW, SWELL = 28, 31           # radius of a quiet stretch, and how much a busy one adds
WIDEST = 126                     # beyond this the whole form is drawn in, so that it never reaches the numbers beside it
SOFTEN = 4.2                     # a month also widens its neighbours, about this many months to each side
WALL = 6
SEEN = 26                        # how many layers below the rim can be seen into
TURN = 80                        # seconds for one turn

# the copper is that of the line below the vase (tools/materials.py): the metal, its shaded edge, the light on it
THEMES = {
    "light": dict(ink="#1f2328", soft="#59636e", edge="#1f2328", copper="#bd7249", shade="#6f3a1f", shine="#ffd9c0", clay=("#f1ebdf", "#ffffff", "#dfd6c5"),
                  inside=("#efe9dd", "#cfc5b1"), bead="#faf7f0", line=.62),
    "dark": dict(ink="#f0f6fc", soft="#9198a1", edge="#1a1d21", copper="#c97e53", shade="#7c4527", shine="#ffe2cd", clay=("#dcd5c8", "#f4efe6", "#bfb5a3"),
                 inside=("#cdc5b6", "#857b6b"), bead="#f4efe6", line=.72),
}


# ---- the numbers ----
def fetch():
    """{date: contributions} for every day since the account was opened, as a visitor to the profile sees them."""
    token = os.environ.get("GITHUB_TOKEN", "")
    this_year = dt.date.today().year
    days = {}
    for year in range(first_year(token), this_year + 1):
        days.update(from_api(year, token) if token else from_page(year))
    return days


def load(url, data=None, token=""):
    """Reads an address. GitHub is sometimes slow to answer, so it is asked up to three times."""
    head = {"User-Agent": "contribution-vase"}
    if token:
        head["Authorization"] = "bearer " + token
    for attempt in (1, 2, 3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, head), timeout=60) as r:
                return r.read().decode("utf-8")
        except OSError:
            if attempt == 3:
                raise
            time.sleep(20 * attempt)


def ask(query, token):
    answer = json.loads(load("https://api.github.com/graphql", json.dumps({"query": query}).encode(), token))
    if answer.get("errors"):
        sys.exit("GitHub did not answer the question: %s" % answer["errors"][0].get("message"))
    return answer["data"]["user"]


def first_year(token):
    if token:
        return int(ask('{user(login:"%s"){createdAt}}' % USER, token)["createdAt"][:4])
    return int(json.loads(load("https://api.github.com/users/" + USER))["created_at"][:4])


def from_api(year, token):
    q = ('{user(login:"%s"){contributionsCollection(from:"%d-01-01T00:00:00Z",to:"%d-12-31T23:59:59Z")'
         '{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}' % (USER, year, year))
    weeks = ask(q, token)["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"] if d["date"][:4] == str(year)}


def from_page(year):
    """Without a token: read the calendar that everyone can see on the profile page."""
    url = "https://github.com/users/%s/contributions?from=%d-01-01&to=%d-12-31" % (USER, year, year)
    page = load(url)
    ids = {}
    for cell in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", page):
        day, name = re.search(r'data-date="([\d-]+)"', cell), re.search(r'id="([^"]+)"', cell)
        if day and name:
            ids[name.group(1)] = day.group(1)
    days = {d: 0 for d in ids.values()}
    for name, words in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)', page):
        number = re.match(r"\s*([\d,]+) contribution", words)
        if name in ids and number:
            days[ids[name]] = int(number.group(1).replace(",", ""))
    if not days:
        sys.exit("The contribution calendar of %d could not be read." % year)
    return days


def repositories():
    """How many public repositories are his own (no copies of other people's), and the languages most of them are in."""
    found = json.loads(load("https://api.github.com/users/%s/repos?type=owner&per_page=100" % USER, token=os.environ.get("GITHUB_TOKEN", "")))
    own = [x for x in found if not x["fork"] and not x["private"] and x["name"].lower() != USER.lower()]
    tally = {}
    for x in own:
        if x["language"]:
            tally[x["language"]] = tally.get(x["language"], 0) + 1
    return len(own), [k for k, _ in sorted(tally.items(), key=lambda kv: (-kv[1], kv[0]))]


# ---- from numbers to a form ----
class Vase:
    def __init__(self, days, today):
        self.today = today
        busy = sorted(d for d, c in days.items() if c and d <= today.isoformat())
        if not busy:
            sys.exit("There are no contributions to print yet.")
        self.days = {d: days[d] for d in busy}
        self.total = sum(self.days.values())
        month = dt.date.fromisoformat(busy[0]).replace(day=1)
        self.months = []
        while month <= today:
            self.months.append(month)
            month = (month + dt.timedelta(days=32)).replace(day=1)
        self.count = [sum(c for d, c in self.days.items() if d[:7] == m.strftime("%Y-%m")) for m in self.months]
        swell = smooth(smooth([math.sqrt(c) for c in self.count], SOFTEN), 1.2)
        fit = min(1.0, (WIDEST - NARROW) / (SWELL * max(swell)))
        self.radius = [NARROW + SWELL * fit * s for s in swell]
        self.step = TALL / len(self.months)

    def height(self, i):
        return FOOT - i * self.step

    def year_total(self, year):
        return sum(c for d, c in self.days.items() if d[:4] == str(year))


def smooth(values, width):
    out = []
    for i in range(len(values)):
        w = [math.exp(-.5 * ((i - j) / width) ** 2) for j in range(len(values))]
        out.append(sum(a * b for a, b in zip(w, values)) / sum(w))
    return out


# ---- from the form to a drawing ----
def num(v):
    return ("%.1f" % v).rstrip("0").rstrip(".") if "." in "%.1f" % v else "%.1f" % v


def arc(r, a, b, start=True):
    """Part of a circle from angle a to angle b, seen from above."""
    far, way = (1 if abs(b - a) > math.pi else 0), (1 if b > a else 0)
    s = "M%s %s" % (num(r * math.cos(a)), num(r * math.sin(a))) if start else "L%s %s" % (num(r * math.cos(a)), num(r * math.sin(a)))
    return s + "A%s %s 0 %d %d %s %s" % (num(r), num(r), far, way, num(r * math.cos(b)), num(r * math.sin(b)))


def near_side(r, y):
    return "M%s %sA%s %s 0 0 0 %s %s" % (num(AXIS - r), num(y), num(r), num(r * TILT), num(AXIS + r), num(y))


def sides(r, y, r2, y2):
    return "".join("M%s %sL%s %s" % (num(AXIS + k * r), num(y), num(AXIS + k * r2), num(y2)) for k in (-1, 1))


def wall(r, y, r2, y2):
    """The near side of one layer, from its own edge up to the edge of the next one."""
    return near_side(r, y) + "L%s %sA%s %s 0 0 1 %s %sZ" % (num(AXIS + r2), num(y2), num(r2), num(r2 * TILT), num(AXIS - r2), num(y2))


def ellipse(r, y):
    return "M%s %sa%s %s 0 1 0 %s 0a%s %s 0 1 0 %s 0Z" % (
        num(AXIS - r), num(y), num(r), num(r * TILT), num(2 * r), num(r), num(r * TILT), num(-2 * r))


def day_angle(day, month):
    """Where a day stands on its layer. Day 1 starts at the front."""
    return 2 * math.pi * day / calendar.monthrange(month.year, month.month)[1] + math.pi / 2


def draw(vase, theme):
    t = THEMES[theme]
    n, out = len(vase.months), []
    add = out.append
    laid = .036                                       # seconds between two layers while it prints
    unfinished = vase.today.day < calendar.monthrange(vase.today.year, vase.today.month)[1]
    add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
        % (WIDTH, HEIGHT, WIDTH, HEIGHT, "A vase printed from %d contributions" % vase.total))
    add("<style>"
        ".l{fill:url(#clay);stroke:%(edge)s;stroke-opacity:%(line)s;stroke-width:.75}.i,.w{stroke:none}.i{fill:url(#in)}.e{fill:none}"
        ".k path{fill:none;stroke-linecap:round;vector-effect:non-scaling-stroke}.k1{stroke:%(shade)s;stroke-width:3.5}.k2{stroke:%(copper)s;stroke-width:2.5}.k3{stroke:%(shine)s;stroke-width:.75}"
        ".p,.q{fill:none;stroke-linecap:round;vector-effect:non-scaling-stroke}.p{stroke:%(edge)s;stroke-width:5.8;stroke-opacity:.75}"
        ".q{stroke:%(bead)s;stroke-width:4.3}"
        ".n{fill:url(#clay);stroke:%(edge)s;stroke-opacity:.8;stroke-width:.9;stroke-linejoin:round}"
        "text{font:12.5px -apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;fill:%(soft)s;"
        "font-variant-numeric:tabular-nums}.now{fill:%(ink)s;font-weight:600}.s{font-size:11px}"
        "@keyframes turn{to{transform:rotate(-360deg)}}@keyframes back{to{transform:rotate(360deg)}}"
        "@keyframes lay{0%%{opacity:.1}1%%{opacity:1;stroke:%(copper)s;stroke-opacity:1}}"
        "@keyframes show{from{opacity:0}}" % t
        + ".t{animation:turn %ds steps(%d) infinite}.b{animation:back %ds steps(%d) infinite}" % (TURN, TURN * 15, TURN, TURN * 15)
        + ".l{animation:lay 1.1s ease-out backwards}.f{animation:show .5s ease-out backwards}"
        "@media (prefers-reduced-motion:reduce){.t,.b,.l,.f{animation:none}}"
        "</style>")
    add('<defs><linearGradient id="clay"><stop stop-color="%s"/><stop offset=".3" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient><linearGradient id="in" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="%s" y2="%s"><stop stop-color="%s"/>'
        '<stop offset="1" stop-color="%s"/></linearGradient></defs>'
        % (t["clay"] + (num(vase.height(n - 1) - vase.radius[-1] * TILT), num(vase.height(n - 1) + vase.radius[-1] * TILT)) + t["inside"]))

    for i, month in enumerate(vase.months):
        r, y, wait = vase.radius[i], vase.height(i), "animation-delay:%.2fs" % (i * laid)
        last = i == n - 1
        days_in = calendar.monthrange(month.year, month.month)[1]
        if last and unfinished:
            # this month: a bead of fresh clay on the rim, laid as far as today
            bead = arc(r - WALL / 2, day_angle(0, month) + .05, day_angle(vase.today.day, month))
            add('<g transform="translate(%d %s) scale(1 %s)"><g class="t"><g class="f" style="%s"><path class="p" d="%s"/><path class="q" d="%s"/></g></g></g>'
                % (AXIS, num(y + vase.step / 2), TILT, wait, bead, bead))
        elif i < n - SEEN:
            # covered by the layers above it: a plain disc looks the same and is lighter to draw
            add('<ellipse class="l" style="%s" cx="%d" cy="%s" rx="%s" ry="%s"/>' % (wait, AXIS, num(y), num(r), num(r * TILT)))
        else:
            # near the rim one can look inside: the back of the layer first, then its front, then the line along it
            above = i if last or (i == n - 2 and unfinished) else i + 1
            up, top = vase.radius[above], vase.height(above)
            inner = ellipse(r - WALL, y)
            if above == i:                            # the rim: the top of the wall
                body = '<path fill-rule="evenodd" d="%s%s"/>' % (ellipse(r, y), inner)
            else:
                body = ('<path class="i" fill-rule="evenodd" d="%s%s"/><path class="e" d="%s"/><path class="w" d="%s"/><path class="e" d="%s"/>'
                        % (inner, ellipse(up - WALL, top), inner, wall(r, y, up, top), near_side(r, y) + sides(r, y, up, top)))
            add('<g class="l" style="%s">%s</g>' % (wait, body))
        marks = ""
        for day in range(1, days_in + 1):
            c = vase.days.get("%s-%02d" % (month.strftime("%Y-%m"), day), 0)
            if c:
                middle, half = day_angle(day - .5, month), math.radians(2.5 + 3.6 * math.sqrt(c))
                a, b, q = middle - half, middle + half, r
                if last:                              # nothing is laid beyond the nozzle
                    a, b = max(a, day_angle(0, month) + .06), min(b, day_angle(vase.today.day, month) - .02)
                    q = r - WALL / 2 if unfinished else r
                marks += arc(q, a, b)
        if marks:
            add('<g transform="translate(%d %s) scale(1 %s)"><g class="f" style="%s"><g class="k t"><path class="k1" d="%s"/><path class="k2" d="%s"/><path class="k3" d="%s"/></g></g></g>'
                % (AXIS, num(y + vase.step / 2 if last and unfinished else y), TILT, wait, marks, marks, marks))

    # the nozzle stands over the open end of this month's layer and goes round with it, upright all the way
    end, r, y = math.degrees(day_angle(vase.today.day, vase.months[-1])), vase.radius[-1] - WALL / 2, vase.height(n - 1)
    add('<g transform="translate(%d %s) scale(1 %s)"><g class="f" style="animation-delay:%.2fs"><g class="t">'
        '<g transform="rotate(%s) translate(%s 0) rotate(%s)"><g class="b"><g transform="scale(1 %s) translate(0 -2)">'
        '<path class="n" d="M-2 0L-6.5 -17H6.5L2 0Z"/><path class="n" d="M-9 -17H9V-25H-9Z"/><path class="n" d="M-7.5 -25H7.5V-58H-7.5Z"/>'
        '<path class="n" style="fill:none;stroke-opacity:.45" d="M-5 -17V-25M-1 -17V-25M3 -17V-25M-7.5 -31H7.5"/>'
        "</g></g></g></g></g></g>"
        % (AXIS, num(y), TILT, n * laid, num(end), num(r), num(-end), num(1 / TILT)))

    # the years, and what each of them holds
    add('<text class="s" x="%d" y="%s" text-anchor="end">contributions</text>' % (WIDTH - 6, num(vase.height(sum(i for i, m in enumerate(vase.months) if m.year == vase.today.year) / sum(m.year == vase.today.year for m in vase.months)) - 18)))
    for year in range(vase.months[0].year, vase.today.year + 1):
        rows = [i for i, m in enumerate(vase.months) if m.year == year]
        y = vase.height(sum(rows) / len(rows)) + 4.5
        now = ' class="now"' if year == vase.today.year else ""
        add('<text%s x="6" y="%s">%d</text><text%s x="%d" y="%s" text-anchor="end">%d</text>'
            % (now, num(y), year, now, WIDTH - 6, num(y), vase.year_total(year)))
    add("</svg>")
    return "\n".join(out)


# ---- the numbers in the README ----
def words(vase):
    return "%d contributions on %d days since %s, %d of them this year." % (
        vase.total, len(vase.days), vase.months[0].strftime("%B %Y"), vase.year_total(vase.today.year))


def repo_words(count, languages):
    top = languages[:4]
    return "%d public repositories of my own, most of them in %s." % (count, ", ".join(top[:-1]) + " and " + top[-1])


def put(text, mark, sentence):
    """Replaces what stands between <!-- mark --> and <!-- /mark -->."""
    return re.sub(r"(<!-- %s -->).*?(<!-- /%s -->)" % (mark, mark), lambda m: m.group(1) + sentence + m.group(2), text, flags=re.S)


def main():
    offline = "--offline" in sys.argv
    if offline:
        days = json.load(open(SAVED))
    else:
        days = {d: c for d, c in sorted(fetch().items()) if c}
        with open(SAVED, "w") as f:
            json.dump(days, f, indent=0)
    vase = Vase(days, dt.date.today())
    for theme in THEMES:
        with open(os.path.join(ROOT, "art", "vase-%s.svg" % theme), "w", encoding="utf-8") as f:
            f.write(draw(vase, theme))
    print(words(vase), "%d layers." % len(vase.months))

    page = os.path.join(ROOT, "README.md")
    old = open(page, encoding="utf-8").read()
    new = put(old, "contributions", words(vase))
    if not offline:
        new = put(new, "repositories", repo_words(*repositories()))
    if new != old:
        with open(page, "w", encoding="utf-8") as f:
            f.write(new)


if __name__ == "__main__":
    main()
