"""Draw the static artwork used by README.md, in a light and a dark version.

    pip install -r scripts/requirements.txt
    python scripts/build_assets.py

The app screens are illustrations of each product category. They are not
screenshots, and nothing in them comes from an employer or a client.
"""

from __future__ import annotations

from pathlib import Path

from svgkit import DARK, THEMES, Theme, circle, document, rect, smooth, text, width

ASSETS = Path(__file__).resolve().parent.parent / "assets"
W = 840

MINT, SKY, IRIS, ROSE, AMBER = "#3ee6b0", "#6cc4ff", "#a5a0ff", "#ff7d9c", "#ffc857"


def save(name: str, theme: Theme, svg: str) -> None:
    path = ASSETS / f"{name}-{theme.name}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


def bar(x, y, w, o=0.6, h=5, fill="#fff") -> str:
    return rect(x, y, w, h, h / 2, fill, extra=f'fill-opacity="{o}"')


# --- App screens ------------------------------------------------------------
# Each draws inside a 150 x 300 phone with its origin at the top left corner.


def phone(x: float, y: float, screen: str, base: str, uid: str, tilt: float = 0) -> str:
    return (
        f'<g transform="translate({x} {y}) rotate({tilt} 75 150)">'
        + rect(-5, -5, 160, 310, 27, "#1d1f25", "#4a4d56")
        + f'<clipPath id="{uid}"><rect width="150" height="300" rx="22"/></clipPath>'
        + f'<g clip-path="url(#{uid})">' + rect(0, 0, 150, 300, 0, base) + screen + "</g>"
        + rect(56, 8, 38, 9, 4.5, "#000") + "</g>"
    )


def streets(o: float = 0.07) -> str:
    d = "M-10 70L160 40M-10 130L160 105M-10 190L160 170M30 0L50 300M85 0L100 300M130 0L140 300"
    return f'<path d="{d}" stroke="#fff" stroke-opacity="{o}" stroke-width="5"/>'


def route(d: str, colour: str) -> str:
    return (
        f'<path d="{d}" stroke="#fff" stroke-opacity=".18" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="{d}" pathLength="100" class="draw" stroke="{colour}" stroke-width="4" stroke-linecap="round"/>'
    )


def pill(x, y, label, colour, size=8.5) -> str:
    w = width(label, size, "strong") + 14
    return rect(x, y, w, 16, 8, colour, extra='fill-opacity=".18"') + text(
        label, x + 7, y + 11, size, colour, "strong")


def screen_tracking() -> str:
    dots = "".join(circle(24 + i * 34, 257, 4.5, MINT if i < 3 else "#33403f") for i in range(4))
    return (
        streets() + route("M36 178C36 140 74 146 77 116S116 92 112 58", MINT)
        + circle(36, 178, 6, "#0b1a1b", MINT, 3) + circle(112, 58, 11, MINT, extra='fill-opacity=".22"')
        + circle(112, 58, 5, MINT) + rect(8, 206, 134, 86, 16, "#0d1415", "#2a3534")
        + pill(18, 216, "In transit", MINT) + bar(98, 221, 32, 0.35)
        + rect(24, 255.5, 68, 3, 1.5, MINT) + rect(92, 255.5, 34, 3, 1.5, "#33403f") + dots
        + bar(18, 274, 62)
    )


def screen_ride() -> str:
    return (
        streets() + route("M44 170C50 136 88 150 90 114S112 88 104 62", IRIS)
        + rect(38, 164, 12, 12, 3, "#fff") + circle(104, 62, 11, IRIS, extra='fill-opacity=".24"')
        + circle(104, 62, 5, IRIS) + rect(8, 208, 134, 84, 16, "#10111f", "#2d2f4a")
        + text("Driver arriving", 18, 227, 9.5, "#fff", "strong")
        + rect(18, 235, 114, 4, 2, "#2d2f4a") + rect(18, 235, 74, 4, 2, IRIS)
        + circle(31, 265, 12, IRIS) + bar(50, 257, 44) + bar(50, 268, 28, 0.3)
        + rect(104, 256, 28, 18, 9, "#fff")
    )


def screen_freight() -> str:
    out = text("Loads", 14, 48, 17, "#fff", "title") + circle(128, 42, 9, SKY)
    for i, (label, colour, done) in enumerate(
        (("In transit", SKY, 70), ("Booked", AMBER, 14), ("Delivered", MINT, 106))
    ):
        y = 66 + i * 76
        out += (
            rect(8, y, 134, 66, 13, "#171c26", "#2a3140") + bar(18, y + 15, 38, 0.75)
            + pill(134 - width(label, 8.5, "strong") - 14, y + 9, label, colour)
            + rect(22, y + 38, 106, 3, 1.5, "#303848") + rect(22, y + 38, done, 3, 1.5, colour)
            + circle(22, y + 39.5, 4, "#171c26", colour, 2) + rect(124, y + 35.5, 8, 8, 2, colour)
            + bar(18, y + 52, 26, 0.3) + bar(106, y + 52, 26, 0.3)
        )
    return out


HEART = "M0 5C-9 -1 -7 -9 -2.500 -9C-1 -9 0 -8 0 -7C0 -8 1 -9 2.500 -9C7 -9 9 -1 0 5Z"


def heart(x, y, s, extra="") -> str:
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{HEART}" fill="{ROSE}" {extra}/></g>'


def screen_video() -> str:
    glow = circle(40, 90, 80, "#8a2d6b", extra='fill-opacity=".55"') + circle(
        120, 190, 90, "#3a2a9a", extra='fill-opacity=".55"')
    return (
        glow + '<path d="M62 126l34 21-34 21z" fill="#fff" fill-opacity=".92"/>'
        + pill(14, 30, "Live", ROSE) + heart(128, 172, 1.35) + bar(120, 182, 16, 0.6, 4)
        + rect(119, 198, 18, 13, 5, "#fff", extra='fill-opacity=".85"') + bar(120, 217, 16, 0.6, 4)
        + circle(128, 240, 10, AMBER) + rect(123.5, 236, 9, 8, 1.5, "#2a1030")
        + "".join(heart(128, 160, 0.8, f'class="float" style="animation-delay:{i}s"') for i in range(3))
        + bar(14, 256, 46, 0.9) + bar(14, 268, 78, 0.5) + rect(0, 296, 150, 4, 0, "#ffffff40")
        + rect(0, 296, 88, 4, 0, "#fff")
    )


def screen_seller() -> str:
    heights = (18, 27, 22, 36, 31, 46)
    chart = "".join(
        rect(24 + i * 18, 128 - h, 10, h, 3, "#ff8a4c" if i == 5 else "#5a4034")
        for i, h in enumerate(heights))
    out = (text("Orders", 14, 48, 17, "#fff", "title") + rect(8, 62, 134, 78, 13, "#211a17", "#3a2d27") + chart)
    for i, colour in enumerate(("#ff8a4c", AMBER, MINT)):
        y = 150 + i * 46
        out += (rect(8, y, 134, 38, 11, "#211a17", "#3a2d27") + rect(15, y + 7, 24, 24, 7, colour)
                + bar(47, y + 11, 44, 0.75) + bar(47, y + 22, 28, 0.3) + bar(112, y + 16, 20, 0.6))
    return out


def screen_catalog() -> str:
    out = rect(10, 30, 130, 22, 11, "#1a2430", "#2d3a49") + circle(23, 41, 4, "none", "#8fa3b8", 1.6)
    out += bar(34, 38.5, 44, 0.35)
    for i in range(3):
        out += rect(10 + i * 44, 60, 38, 15, 7.5, SKY if i == 0 else "#1a2430")
    for i, colour in enumerate((SKY, AMBER, ROSE, MINT, IRIS, "#ff8a4c")):
        x, y = 10 + (i % 2) * 68, 84 + (i // 2) * 78
        out += (rect(x, y, 62, 70, 11, "#151d27", "#2d3a49")
                + rect(x + 6, y + 6, 50, 34, 7, colour, extra='fill-opacity=".8"')
                + bar(x + 7, y + 47, 36, 0.75) + bar(x + 7, y + 57, 20, 0.3))
    return out


def rail(x, y, w, reached, colour, base) -> str:
    """A five-stop route, travelled up to stop `reached` (0 to 4)."""
    xs = [x + i * w / 4 for i in range(5)]
    out = f'<path d="M{x} {y}H{x + w}" stroke="#fff" stroke-opacity=".3" stroke-width="2" stroke-dasharray="2 4"/>'
    out += rect(x, y - 1, xs[reached] - x, 2, 1, "#fff")
    for i, stop in enumerate(xs):
        if i == reached:
            out += circle(stop, y, 5.5, colour) + circle(stop, y, 2, base)
        elif i < reached:
            out += circle(stop, y, 2.5, "#fff")
        else:
            out += circle(stop, y, 2.8, base, "#ffffff80", 1.2)
    return out


def screen_offline() -> str:
    base, accent = "#0f1013", DARK.accent
    out = text("Deliveries", 14, 48, 17, "#fff", "title")
    out += rect(8, 60, 134, 30, 6, AMBER, extra='fill-opacity=".16"') + rect(8, 60, 2.5, 30, 1, AMBER)
    out += text("Offline, 2 changes saved", 17, 78.5, 9, AMBER, "strong")
    for i, (reached, waiting) in enumerate(((3, False), (2, True), (1, True))):
        y = 102 + i * 64
        out += bar(14, y + 4, 34, 0.85) + bar(106, y + 4, 30, 0.85) + rail(17, y + 24, 116, reached, accent, base)
        out += (circle(17, y + 42, 3, AMBER) + bar(25, y + 40, 46, 0.55, 4, AMBER)) if waiting else bar(14, y + 40, 38, 0.35, 4)
        out += f'<path d="M0 {y + 56}H150" stroke="#fff" stroke-opacity=".18" stroke-dasharray="4 4"/>'
    return out


def console(x: float, y: float) -> str:
    """A browser window, 300 x 200, with a dispatch board in it."""
    base, accent = "#0f1013", DARK.accent
    out = (f'<g transform="translate({x} {y})">' + rect(-4, -4, 308, 208, 14, "#1d1f25", "#4a4d56")
           + '<clipPath id="w"><rect width="300" height="200" rx="10"/></clipPath><g clip-path="url(#w)">'
           + rect(0, 0, 300, 200, 0, base) + rect(0, 0, 300, 20, 0, "#1a1c22"))
    out += "".join(circle(12 + i * 10, 10, 2.8, "#4a4d56") for i in range(3)) + rect(48, 5, 120, 10, 5, "#2a2d35")
    out += text("Dispatch board", 14, 44, 14, "#fff", "title") + rail(20, 64, 168, 3, accent, base)
    for i, (colour, label) in enumerate(((accent, "Late"), (AMBER, "At risk"), (MINT, "On time"), (SKY, "Assigned"))):
        y = 84 + i * 28
        out += (rect(14, y, 180, 22, 6, "#17191f", "#2a2d35") + bar(22, y + 9, 40, 0.75, 4) + bar(70, y + 9, 34, 0.3, 4)
                + pill(188 - width(label, 8.5, "strong") - 14, y + 3, label, colour))
    out += rect(208, 20, 92, 180, 0, "#15171c") + text("Assistant", 217, 44, 10, "#fff", "title")
    for i, w in enumerate((70, 62, 72, 44)):
        out += bar(217, 58 + i * 10, w, 0.45, 4)
    out += pill(217, 104, "[1] Source", accent, 8) + rect(214, 174, 80, 16, 8, "#22252c") + circle(285, 182, 4, accent)
    return out + "</g></g>"


SCREEN_CSS = (
    ".draw{stroke-dasharray:100;animation:draw 7s cubic-bezier(.4,0,.2,1) infinite}"
    "@keyframes draw{0%{stroke-dashoffset:100}45%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}"
    ".float{opacity:0;animation:float 3s ease-out infinite}"
    "@keyframes float{0%{transform:translateY(0);opacity:0}15%{opacity:.9}100%{transform:translateY(-70px);opacity:0}}"
)

WORK = {
    # name: (screen, screen base colour, card tint, title)
    "sydro": (screen_video, "#1a1024", ROSE, "Illustration: a full-screen video with live, like, comment and gift controls"),
    "wanza-express": (screen_tracking, "#0b1a1b", MINT, "Illustration: a parcel moving along its route on a map"),
    "trucksload": (screen_freight, "#0d1017", SKY, "Illustration: a list of freight loads with delivery status"),
    "classy-trips": (screen_ride, "#0e0f1d", IRIS, "Illustration: a ride in progress with the driver arriving"),
    "ashewa-seller": (screen_seller, "#15100e", "#ff8a4c", "Illustration: a seller's order chart and order list"),
    "mini-catalog": (screen_catalog, "#0e141b", AMBER, "Illustration: a product catalogue with search and category filters"),
}


def work_cards(t: Theme) -> None:
    for name, (screen, base, tint, title) in WORK.items():
        body = (
            f'<clipPath id="card"><rect width="400" height="270" rx="16"/></clipPath><g clip-path="url(#card)">'
            + rect(0, 0, 400, 270, 0, t.raised)
            + rect(0, 0, 400, 270, 0, tint, extra=f'fill-opacity="{0.10 if t is DARK else 0.20}"')
            + f'<path d="M-10 236C70 236 80 150 160 150S300 70 410 70" stroke="{tint}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
            + phone(125, 28, screen(), base, "s") + "</g>"
            + rect(0.5, 0.5, 399, 269, 16, "none", t.line)
        )
        save(f"work/{name}", t, document(400, 270, title, body, SCREEN_CSS))


def client_cards(t: Theme) -> None:
    """The two CourierFlow clients, side by side under the API diagram."""
    for name, art, title in (
        ("courierflow-mobile", phone(125, 28, screen_offline(), "#0f1013", "s"),
         "Illustration: a courier's deliveries while offline, with two changes waiting to be sent"),
        ("courierflow-web", console(50, 35),
         "Illustration: a dispatch board in a browser, with an assistant next to it"),
    ):
        body = (
            '<clipPath id="card"><rect width="400" height="270" rx="16"/></clipPath><g clip-path="url(#card)">'
            + rect(0, 0, 400, 270, 0, t.raised)
            + rect(0, 0, 400, 270, 0, t.accent, extra='fill-opacity=".1"')
            + art + "</g>" + rect(0.5, 0.5, 399, 269, 16, "none", t.line)
        )
        save(f"work/{name}", t, document(400, 270, title, body))


# --- Banner -----------------------------------------------------------------


def banner(t: Theme) -> None:
    h = 340
    path = "M-10 292H470C560 292 566 196 640 196S700 120 760 96S820 60 850 52"
    body = (
        f'<clipPath id="b"><rect width="{W}" height="{h}" rx="20"/></clipPath><g clip-path="url(#b)">'
        + rect(0, 0, W, h, 0, t.bg)
        + circle(690, 170, 260, "url(#glow)")
        + text("Addis Ababa, Ethiopia (UTC+3)", 44, 62, 15, t.muted, "strong")
        + text("Muhidin Nasir", 41, 138, 74, t.fg, "display", tracking=-2)
        + text("Senior Mobile Application Engineer", 44, 182, 23, t.fg, "strong")
        + text("Flutter, Dart, Android and iOS", 44, 211, 18, t.muted)
    )
    lines = (
        "5+ years shipping Flutter apps to the stores",
        "Tests and real-device checks before review",
        "Now building the backend side in public",
    )
    for i, line in enumerate(lines):
        body += f'<g class="say s{i}">' + text(line, 44, 256, 18, t.accent, "strong") + "</g>"
    body += (
        f'<path d="{path}" stroke="{t.line_strong}" stroke-width="3" stroke-dasharray="1 9" stroke-linecap="round"/>'
        + "".join(circle(x, 292, 5, t.bg, t.line_strong, 2.5) for x in (44, 190, 336))
        + f'<g class="moving"><circle r="13" fill="{t.accent}" fill-opacity=".2"/><circle r="6" fill="{t.accent}"/>'
        f'<animateMotion dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .55 1" path="{path}"/></g>'
        + phone(592, 26, screen_tracking(), "#0b1a1b", "p", 7)
        + "</g>" + rect(0.5, 0.5, W - 1, h - 1, 20, "none", t.line)
    )
    css = SCREEN_CSS + (
        ".say{opacity:0;animation:say 12s infinite}.s1{animation-delay:4s}.s2{animation-delay:8s}"
        "@keyframes say{0%{opacity:0;transform:translateY(8px)}4%,30%{opacity:1;transform:none}"
        "34%,100%{opacity:0;transform:translateY(-8px)}}"
        "@media (prefers-reduced-motion:reduce){.s0{opacity:1}}"
    )
    glow = (f'<radialGradient id="glow"><stop stop-color="{t.accent}" stop-opacity=".22"/>'
            f'<stop offset="1" stop-color="{t.accent}" stop-opacity="0"/></radialGradient>')
    title = "Muhidin Nasir, Senior Mobile Application Engineer. Flutter, Dart, Android and iOS. Addis Ababa, Ethiopia."
    save("banner", t, document(W, h, title, body, css, glow))


# --- CourierFlow ------------------------------------------------------------


def courierflow(t: Theme) -> None:
    h = 330
    mono = t.fg

    def node(x, y, w, title, sub, strong=False):
        return (rect(x, y, w, 58, 12, t.raised, t.accent if strong else t.line_strong)
                + text(title, x + 14, y + 25, 15, mono, "strong") + text(sub, x + 14, y + 44, 12.5, t.muted))

    wires = ("M210 183H282", "M482 165C530 165 520 95 566 95", "M482 183H566", "M482 201C530 201 520 271 566 271")
    body = (
        rect(0.5, 0.5, W - 1, h - 1, 18, t.bg, t.line)
        + text("CourierFlow API", 32, 52, 30, t.fg, "title", tracking=-0.4)
        + text("Courier dispatch backend, built in public", 32, 78, 15, t.muted)
        + "".join(f'<path d="{d}" stroke="{t.line_strong}" stroke-width="2"/>' for d in wires)
        + "".join(
            f'<circle class="moving" r="4.500" fill="{t.accent}"><animateMotion dur="2.800s" begin="-{b}s" '
            f'repeatCount="indefinite" path="{d}"/></circle>' for d, b in zip(wires, (0, 0.9, 1.4, 1.9)))
        + node(32, 154, 178, "Clients", "Mobile, web, tracking")
        + node(282, 154, 200, "FastAPI", "Roles, states, idempotency", True)
        + node(566, 66, 242, "PostgreSQL 16", "Shipments and event history")
        + node(566, 154, 242, "Dispatch advisor", "Rule-based SLA risk")
        + node(566, 242, 242, "Procedure search", "BM25 and n-grams, with citations")
    )
    x = 32
    for label in ("37 tests", "6 decision records", "CI on PostgreSQL 16"):
        w = width(label, 13.5, "strong") + 24
        body += rect(x, 262, w, 30, 15, t.raised, t.line_strong) + text(label, x + 12, 282, 13.5, t.fg, "strong")
        x += w + 8
    title = ("CourierFlow API architecture: clients call a FastAPI service backed by PostgreSQL 16, "
             "a rule-based dispatch advisor and procedure search with citations")
    save("work/courierflow", t, document(W, h, title, body))


# --- Roadmap ----------------------------------------------------------------

PHASES = (
    ("done", "v1.0.0", "Backend API", ("Auth, shipments,", "events, metrics")),
    ("done", "v1.0.0", "Assistant", ("Streaming answers", "with citations")),
    ("done", "v1.0.0", "Mobile app", ("Offline-first Flutter", "and Kotlin")),
    ("done", "v1.0.0", "Web console", ("Next.js, with a demo", "in the browser")),
    ("plan", "Planned", "Live cloud", ("AWS, from the", "checked Terraform")),
)


def roadmap(t: Theme) -> None:
    h, step = 196, 158
    xs = [36 + i * step for i in range(5)]
    y = 72
    body = rect(0.5, 0.5, W - 1, h - 1, 18, t.bg, t.line)
    last_done = max(i for i, phase in enumerate(PHASES) if phase[0] == "done")
    body += f'<path d="M{xs[last_done]} {y}H{W - 30}" stroke="{t.line_strong}" stroke-width="3" stroke-dasharray="1 9" stroke-linecap="round"/>'
    body += f'<path d="M{xs[0]} {y}H{xs[last_done]}" stroke="{t.accent}" stroke-width="3"/>'
    for x, (state, label, name, detail) in zip(xs, PHASES):
        cx = x + 8
        if state == "done":
            body += circle(cx, y, 10, t.accent) + f'<path d="M{cx - 4} {y}l3 3.500l5.500-6.500" stroke="{t.accent_fg}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            body += circle(cx, y, 8, t.bg, t.line_strong, 2.5)
        body += text(label, x, y - 28, 13, t.accent if state != "plan" else t.subtle, "strong")
        body += text(name, x, y + 42, 15.5, t.fg, "title")
        for i, line in enumerate(detail):
            body += text(line, x, y + 65 + i * 18, 13, t.muted)
    title = ("Roadmap: the backend API, dispatch assistant, mobile app and web console are released as v1.0.0. "
             "Running it live in the cloud is planned")
    save("roadmap", t, document(W, h, title, body))


# --- Buttons and footer -----------------------------------------------------


def buttons(t: Theme) -> None:
    for slug, label, primary in (
        ("portfolio", "Portfolio", True), ("resume", "Résumé", False),
        ("linkedin", "LinkedIn", False), ("email", "Email", False),
    ):
        w = round(width(label, 15, "strong") + 44)
        fill, edge, ink = (t.accent, t.accent, t.accent_fg) if primary else (t.raised, t.line_strong, t.fg)
        body = rect(0.5, 0.5, w - 1, 39, 19.5, fill, edge) + text(label, w / 2, 25.5, 15, ink, "strong", "middle")
        save(f"buttons/{slug}", t, document(w, 40, label, body))


def footer(t: Theme) -> None:
    h = 90
    d = smooth([(0, 62), (250, 62), (420, 30), (590, 62), (W, 62)])
    body = (
        f'<path d="{d}" stroke="{t.line_strong}" stroke-width="3" stroke-dasharray="1 9" stroke-linecap="round"/>'
        + circle(420, 30, 7, t.accent) + circle(420, 30, 14, t.accent, extra='fill-opacity=".2"')
        + f'<circle class="moving" r="5" fill="{t.accent}"><animateMotion dur="9s" repeatCount="indefinite" path="{d}"/></circle>'
    )
    save("footer", t, document(W, h, "", body))


def main() -> None:
    for theme in THEMES:
        banner(theme)
        work_cards(theme)
        courierflow(theme)
        client_cards(theme)
        roadmap(theme)
        buttons(theme)
        footer(theme)


if __name__ == "__main__":
    main()
