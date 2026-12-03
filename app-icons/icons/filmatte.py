"""filmatte: icon concepts. Each variant returns a full 1024x1024 SVG string."""
import math  # noqa: F401
from lib import T, blur, lin, rad, doc  # noqa: F401


def v1():
    cx, cy, R = 470, 452, 270
    holes = [(cx + 152 * math.cos(math.radians(a)), cy + 152 * math.sin(math.radians(a))) for a in range(-90, 270, 72)]
    hole_c = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="68"/>' for x, y in holes)

    def wedge(a0, a1, r=R):
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        return f'M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z'
    sprockets = "".join(f'<rect x="{x}" y="{y}" width="26" height="16" rx="5"/>' for x in range(452, 1200, 52) for y in (567, 691))
    frames = "".join(f'<rect x="{x}" y="596" width="140" height="84" rx="10" fill="url(#f{i % 3})"/>'
                     for i, x in enumerate(range(452, 1200, 156)))
    defs = "".join([
        lin("tile", [(0, "#22d3be"), (.5, "#0b8d97"), (1, "#05465c")]),
        rad("sheen", [(0, "#fff", .3), (1, "#fff", 0)], cx=.3, cy=0, r=.8),
        lin("metal", [(0, "#ffffff"), (.4, "#dfe2e8"), (.75, "#a4a9b5"), (1, "#7b808d")], 0, 0, 1, 1),
        lin("metalEdge", [(0, "#fff", 1), (.5, "#fff", .2), (1, "#fff", .6)], 0, 0, 1, 1),
        rad("hub", [(0, "#fbfbfd"), (.6, "#c2c6cf"), (1, "#7f8491")], fx=.35, fy=.3),
        rad("pack", [(0, "#3a3028"), (.55, "#1a1614"), (1, "#0a0908")]),
        lin("strip", [(0, "#2a2a30"), (.5, "#131316"), (1, "#060607")]),
        lin("f0", [(0, "#ffd24a"), (1, "#ff5a3d")], 0, 0, 1, 1),
        lin("f1", [(0, "#ff7ac0"), (1, "#7a4bff")], 0, 0, 1, 1),
        lin("f2", [(0, "#5ad8ff"), (1, "#3a5bff")], 0, 0, 1, 1),
        f'<clipPath id="plate"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>',
        f'<clipPath id="holes">{hole_c}</clipPath>',
        f'<mask id="plateMask" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">'
        f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff"/><g fill="#000">{hole_c}</g></mask>',
        blur("reelShadow", 24, 26), blur("stripShadow", 16, 16), blur("b14", 14), blur("b6", 6, 8), blur("b4", 4),
    ])
    bg = '<rect width="1024" height="1024" fill="url(#tile)"/><rect width="1024" height="1024" fill="url(#sheen)"/>'
    art = f"""
<g transform="rotate(-8 470 636)">
  <rect x="440" y="556" width="800" height="164" fill="#02262e" opacity=".55" filter="url(#stripShadow)"/>
  <rect x="440" y="556" width="800" height="164" fill="url(#strip)"/>
  <g fill="#0c8f98">{sprockets}</g>
  {frames}
  <rect x="440" y="556" width="800" height="3" fill="#fff" opacity=".3"/>
</g>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="#02262e" opacity=".6" filter="url(#reelShadow)"/>
<g clip-path="url(#holes)">
  <rect width="1024" height="1024" fill="#063b47"/>
  <circle cx="{cx}" cy="{cy}" r="212" fill="url(#pack)"/>
  {''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".07" stroke-width="2"/>' for r in range(120, 212, 12))}
</g>
<g mask="url(#plateMask)">
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#metal)"/>
  <g clip-path="url(#plate)" filter="url(#b14)">
    <path d="{wedge(-72, -40)}" fill="#fff" opacity=".9"/>
    <path d="{wedge(108, 140)}" fill="#fff" opacity=".7"/>
    <path d="{wedge(8, 44)}" fill="#3c4250" opacity=".35"/>
    <path d="{wedge(188, 224)}" fill="#3c4250" opacity=".3"/>
  </g>
  <circle cx="{cx}" cy="{cy}" r="{R - 1.5}" fill="none" stroke="url(#metalEdge)" stroke-width="3"/>
  <circle cx="{cx}" cy="{cy}" r="{R - 16}" fill="none" stroke="#4a4f5c" stroke-opacity=".28" stroke-width="2"/>
  <circle cx="{cx}" cy="{cy}" r="{R - 19}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
</g>
<g fill="none">
  {''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="68" stroke="#3c4250" stroke-opacity=".55" stroke-width="3"/>' for x, y in holes)}
  <g clip-path="url(#holes)">{''.join(f'<circle cx="{x:.1f}" cy="{y + 10:.1f}" r="74" stroke="#000" stroke-opacity=".6" stroke-width="16" filter="url(#b4)"/>' for x, y in holes)}</g>
</g>
<circle cx="{cx}" cy="{cy + 4}" r="62" fill="#2a2f3a" opacity=".45" filter="url(#b6)"/>
<circle cx="{cx}" cy="{cy}" r="58" fill="url(#hub)"/>
<circle cx="{cx}" cy="{cy}" r="56.500" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="20" fill="#14161c"/>
<circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>"""
    return doc(defs, bg, art, rim_top=.65, rim_bottom=.18)


def _rr(x, y, w, h, rl, rr):
    """Rounded rect path with separate left/right corner radii."""
    return (f'M{x + rl} {y}H{x + w - rr}' + (f'a{rr} {rr} 0 0 1 {rr} {rr}' if rr else '') + f'V{y + h - rr}'
            + (f'a{rr} {rr} 0 0 1 {-rr} {rr}' if rr else '') + f'H{x + rl}'
            + (f'a{rl} {rl} 0 0 1 {-rl} {-rl}' if rl else '') + f'V{y + rl}'
            + (f'a{rl} {rl} 0 0 1 {rl} {-rl}' if rl else '') + 'Z')


def v2():
    px = 540  # playhead x
    cols = {
        "a": ("#ff8ad1", "#e0389f", "#8f1470"), "b": ("#a99bff", "#6a4dff", "#3620a8"),
        "c": ("#ffe37a", "#ffa51f", "#b85a00"), "d": ("#7df0c8", "#12b98a", "#04684f"),
        "e": ("#8fdcff", "#2f8dff", "#0f47b0"),
    }
    grads = "".join(lin(f"c{k}", [(0, a), (1, b)]) for k, (a, b, c) in cols.items())

    def clip(k, x, y, w, h, rl=26, rr=26, extra=""):
        d = _rr(x, y, w, h, rl, rr)
        return (f'<path d="{_rr(x, y + 16, w, h, rl, rr)}" fill="#05041a" opacity=".55" filter="url(#cs)"/>'
                f'<path d="{_rr(x, y + 12, w, h, rl, rr)}" fill="{cols[k][2]}"/>'
                f'<path d="{d}" fill="url(#c{k})"/>{extra}'
                f'<path d="{d}" fill="url(#gloss2)"/>'
                f'<path d="{_rr(x + 1.5, y + 1.5, w - 3, h - 3, max(rl - 1.5, 0), max(rr - 1.5, 0))}" fill="none" stroke="url(#edge2)" stroke-width="3"/>')

    def thumbs(x0, x1, y, h, step=118):
        return "".join(f'<rect x="{x}" y="{y + 20}" width="{step - 16}" height="{h - 40}" rx="12" fill="#fff" opacity=".3"/>'
                       for x in range(x0, x1 - step + 17, step))

    def wave(x0, x1, y, h, seed):
        out, i = "", 0
        for x in range(x0 + 26, x1 - 26, 20):
            a = (.25 + .75 * abs(math.sin(i * 1.7 + seed) * math.cos(i * .53 + seed * 2))) * (h - 40)
            out += f'<rect x="{x}" y="{y + h / 2 - a / 2:.1f}" width="10" height="{a:.1f}" rx="5" fill="#fff" opacity=".72"/>'
            i += 1
        return out
    lanes = "".join(
        f'<rect x="0" y="{y - 14}" width="1024" height="{h + 40}" fill="#07051c" opacity=".42"/>'
        f'<rect x="0" y="{y - 14}" width="1024" height="3" fill="#000" opacity=".45"/>'
        f'<rect x="0" y="{y + h + 26}" width="1024" height="3" fill="#fff" opacity=".1"/>'
        for y, h in ((286, 104), (440, 144), (634, 104)))
    defs = "".join([
        lin("tile2", [(0, "#4a45b0"), (.45, "#2a2472"), (1, "#120e3c")]),
        rad("sheen2", [(0, "#fff", .22), (1, "#fff", 0)], cx=.25, cy=0, r=.8),
        grads,
        lin("gloss2", [(0, "#fff", .42), (.45, "#fff", .04), (.55, "#000", 0), (1, "#000", .16)]),
        lin("edge2", [(0, "#fff", .85), (.5, "#fff", .1), (1, "#fff", .25)]),
        lin("head", [(0, "#ffffff"), (1, "#cfd3e2")], 0, 156, 0, 272, user=True),
        lin("stem", [(0, "#ffffff"), (1, "#d3d7e6")], px - 9, 0, px + 9, 0, user=True),
        blur("cs", 10), blur("ps", 9, 0),
    ])
    bg = '<rect width="1024" height="1024" fill="url(#tile2)"/><rect width="1024" height="1024" fill="url(#sheen2)"/>'
    g = 22  # half gap of the cut
    art = f"""
{lanes}
{clip("a", 236, 286, 372, 104)}
{clip("b", 636, 286, 420, 104)}
{clip("c", -60, 440, px - g + 60, 144, 30, 0, thumbs(128, px - g, 440, 144))}
{clip("c", px + g, 440, 300, 144, 0, 30, thumbs(px + g + 14, px + g + 300, 440, 144))}
{clip("d", 150, 634, 300, 104, extra=wave(150, 450, 634, 104, 1))}
{clip("e", 478, 634, 330, 104, extra=wave(478, 808, 634, 104, 4))}
<g transform="translate(14 10)" opacity=".5" filter="url(#ps)">
  <rect x="{px - 9}" y="230" width="18" height="606" rx="9" fill="#05041a"/>
  <path d="M{px - 44} 166H{px + 44}V216L{px} 262L{px - 44} 216Z" fill="#05041a" stroke="#05041a" stroke-width="20" stroke-linejoin="round"/>
</g>
<rect x="{px - 9}" y="230" width="18" height="606" rx="9" fill="url(#stem)"/>
<path d="M{px - 44} 166H{px + 44}V216L{px} 262L{px - 44} 216Z" fill="url(#head)" stroke="url(#head)" stroke-width="20" stroke-linejoin="round"/>
<path d="M{px - 46} 159H{px + 46}" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<g stroke="#8d93ab" stroke-width="5" stroke-linecap="round" opacity=".8">
  <path d="M{px - 18} 178V208"/><path d="M{px} 178V208"/><path d="M{px + 18} 178V208"/>
</g>"""
    return doc(defs, bg, art, rim_top=.5, rim_bottom=.14)


def v3():
    W, H, RX = 380, 320, 54
    panes = [(-290, -212, "p0"), (-190, -160, "p1"), (-90, -108, "p2")]
    defs = "".join([
        lin("tile3", [(0, "#ffffff"), (1, "#e3e6ef")]),
        lin("p0", [(0, "#ffe066"), (1, "#ff9a1f")], 0, 0, 1, 1),
        lin("p1", [(0, "#ff8db0"), (1, "#ff2d6f")], 0, 0, 1, 1),
        lin("p2", [(0, "#7fb2ff"), (.55, "#4f5cff"), (1, "#6a2fe0")], 0, 0, 1, 1),
        lin("gl3", [(0, "#fff", .55), (.5, "#fff", .06), (1, "#fff", 0)], 0, 0, .6, 1),
        lin("ed3", [(0, "#fff", .95), (.5, "#fff", .25), (1, "#fff", .55)], 0, 0, 1, 1),
        lin("tri", [(0, "#ffffff"), (1, "#e4e6ff")]),
        blur("ps3", 20, 0), blur("ts3", 8, 8), blur("gs3", 26, 0, 200),
    ])
    bg = '<rect width="1024" height="1024" fill="url(#tile3)"/>'
    body = ""
    for x, y, gid in panes:
        r = f'x="{x}" y="{y}" width="{W}" height="{H}" rx="{RX}"'
        body += (f'<rect x="{x - 26}" y="{y + 26}" width="{W}" height="{H}" rx="{RX}" fill="#2a1a60" opacity=".32" filter="url(#ps3)"/>'
                 f'<rect x="{x - 10}" y="{y + 5}" width="{W}" height="{H}" rx="{RX}" fill="url(#{gid})" opacity=".55"/>'
                 f'<rect {r} fill="url(#{gid})" opacity=".8"/>'
                 f'<rect {r} fill="url(#gl3)"/>'
                 f'<rect x="{x + 2}" y="{y + 2}" width="{W - 4}" height="{H - 4}" rx="{RX - 2}" fill="none" stroke="url(#ed3)" stroke-width="4"/>')
    tx, ty, s = 108, 52, 82
    tri = f'M{tx - s * .62:.1f} {ty - s}L{tx + s:.1f} {ty}L{tx - s * .62:.1f} {ty + s}Z'
    art = f"""
<ellipse cx="512" cy="810" rx="250" ry="26" fill="#3a2a70" opacity=".22" filter="url(#gs3)"/>
<g transform="translate(512 512) skewY(-10)">
  {body}
  <path d="{tri}" fill="#1a0f66" stroke="#1a0f66" stroke-width="30" stroke-linejoin="round" opacity=".4" filter="url(#ts3)"/>
  <path d="{tri}" fill="url(#tri)" stroke="url(#tri)" stroke-width="30" stroke-linejoin="round"/>
</g>"""
    return doc(defs, bg, art, rim_top=.9, rim_bottom=.1, rim_dark=.05)


def v4():
    cx, cy = 512, 512
    R0, R1, R2 = 290, 268, 206

    def wedge(a0, a1, r):
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        return f'M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z'
    da = math.radians(-48)
    dx, dy, dr = cx + 122 * math.cos(da), cy + 122 * math.sin(da), 50

    def tris(x, sign):
        return "".join(f'<path d="M{x + sign * (o - 11)} {cy - 15}L{x + sign * (o + 11)} {cy}L{x + sign * (o - 11)} {cy + 15}Z"/>' for o in (-13, 13))
    defs = "".join([
        lin("tile4", [(0, "#ff7a4a"), (.5, "#ec3a26"), (1, "#a8121f")]),
        rad("sheen4", [(0, "#fff", .3), (1, "#fff", 0)], cx=.3, cy=0, r=.8),
        lin("ring4", [(0, "#5a5e6b"), (.5, "#2b2d36"), (1, "#121318")]),
        lin("face4", [(0, "#3c3f4a"), (1, "#191a20")]),
        lin("metal4", [(0, "#ffffff"), (.4, "#dfe2e8"), (.75, "#a9aeba"), (1, "#80858f")], 0, 0, 1, 1),
        lin("cham4", [(0, "#ffffff"), (.5, "#c9cdd6"), (1, "#6f7480")]),
        lin("edge4", [(0, "#fff", .9), (.5, "#fff", .1), (1, "#fff", .35)]),
        rad("dimple", [(0, "#6f7481"), (.6, "#b4b8c2"), (1, "#f4f5f8")], cx=.5, cy=.5, r=.75, fx=.3, fy=.2),
        lin("dimEdge", [(0, "#3c4250", .7), (.5, "#3c4250", .1), (1, "#fff", 1)]),
        f'<clipPath id="disc4"><circle cx="{cx}" cy="{cy}" r="{R2 - 12}"/></clipPath>',
        f'<clipPath id="dimC"><circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr}"/></clipPath>',
        blur("ws4", 26, 30), blur("b16", 16), blur("b5", 5, 6), blur("b6d", 6),
    ])
    bg = '<rect width="1024" height="1024" fill="url(#tile4)"/><rect width="1024" height="1024" fill="url(#sheen4)"/>'
    art = f"""
<circle cx="{cx}" cy="{cy}" r="{R0}" fill="#4a0510" opacity=".65" filter="url(#ws4)"/>
<circle cx="{cx}" cy="{cy}" r="{R0}" fill="url(#ring4)"/>
<circle cx="{cx}" cy="{cy}" r="{(R0 + R1) / 2}" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="{R0 - R1 - 4}" stroke-dasharray="5 7"/>
<circle cx="{cx}" cy="{cy}" r="{R0 - 1.5}" fill="none" stroke="url(#edge4)" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{R1}" fill="url(#face4)"/>
<circle cx="{cx}" cy="{cy}" r="{R1 - 1}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>
<g fill="#f3f4f8" opacity=".92">{tris(cx - 237, -1)}{tris(cx + 237, 1)}</g>
<rect x="{cx - 5}" y="{cy - 256}" width="10" height="36" rx="5" fill="#ffb347"/>
<circle cx="{cx}" cy="{cy + 8}" r="{R2 + 4}" fill="#000" opacity=".6" filter="url(#b5)"/>
<circle cx="{cx}" cy="{cy}" r="{R2}" fill="url(#cham4)"/>
<circle cx="{cx}" cy="{cy}" r="{R2 - 12}" fill="url(#metal4)"/>
<g clip-path="url(#disc4)">
  <g filter="url(#b16)">
    <path d="{wedge(-74, -44, R2)}" fill="#fff" opacity=".95"/>
    <path d="{wedge(106, 136, R2)}" fill="#fff" opacity=".75"/>
    <path d="{wedge(6, 42, R2)}" fill="#3c4250" opacity=".38"/>
    <path d="{wedge(186, 222, R2)}" fill="#3c4250" opacity=".32"/>
  </g>
  {''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5"/>' for r in range(14, R2 - 12, 9))}
</g>
<circle cx="{cx}" cy="{cy}" r="{R2 - 1.5}" fill="none" stroke="url(#edge4)" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{R2 - 12}" fill="none" stroke="#4a4f5c" stroke-opacity=".3" stroke-width="2"/>
<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr}" fill="url(#dimple)"/>
<g clip-path="url(#dimC)"><circle cx="{dx:.1f}" cy="{dy + 12:.1f}" r="{dr + 6}" fill="none" stroke="#1d2029" stroke-opacity=".55" stroke-width="16" filter="url(#b6d)"/></g>
<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr - 1.5}" fill="none" stroke="url(#dimEdge)" stroke-width="3"/>"""
    return doc(defs, bg, art, rim_top=.6, rim_bottom=.18)


# ---- round 2: variations on the v4 jog wheel that push the "video control" read ----

_VERMILION = [(0, "#ff7a4a"), (.5, "#ec3a26"), (1, "#a8121f")]


def _tile(gid, stops, sheen=.3):
    defs = lin(gid, stops) + rad(gid + "S", [(0, "#fff", sheen), (1, "#fff", 0)], cx=.3, cy=0, r=.8)
    return defs, f'<rect width="1024" height="1024" fill="url(#{gid})"/><rect width="1024" height="1024" fill="url(#{gid}S)"/>'


def _sym(kind, x, y, s, c, rw=6, extra=""):
    """Transport symbol centred on (x, y), half-height s, colour c, corners rounded by a stroke of width rw."""
    a = f'fill="{c}" stroke="{c}" stroke-width="{rw}" stroke-linejoin="round" {extra}'

    def tri(x0, w, d):
        return f'M{x0 - d * w / 2:.1f} {y - s:.1f}L{x0 + d * w / 2:.1f} {y:.1f}L{x0 - d * w / 2:.1f} {y + s:.1f}Z'
    if kind == "play":
        w = s * 1.72
        return f'<path d="{tri(x + w / 9, w, 1)}" {a}/>'
    if kind in ("ff", "rew"):
        d, w = (1, s * 1.2) if kind == "ff" else (-1, s * 1.2)
        return f'<path d="{tri(x - (w + rw) / 2, w, d)}{tri(x + (w + rw) / 2, w, d)}" {a}/>'
    if kind == "stop":
        q = s * .82
        return f'<rect x="{x - q:.1f}" y="{y - q:.1f}" width="{2 * q:.1f}" height="{2 * q:.1f}" rx="{q * .12:.1f}" {a}/>'
    if kind == "rec":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s * .92:.1f}" {a}/>'
    if kind == "pause":
        q = s * .5
        return "".join(f'<rect x="{x0:.1f}" y="{y - s:.1f}" width="{q:.1f}" height="{2 * s:.1f}" rx="2" {a}/>' for x0 in (x - q * 1.45, x + q * .45))
    raise ValueError(kind)


def _jog(cx, cy, R0, R1, R2, shadow="#4a0510", shadow_op=.65, dimple=True, ring=True):
    """The v4 wheel: knurled shuttle ring (R0 outer, R1 face) and spun-aluminium disc (R2). Returns (defs, ring, disc)."""
    k = R2 / 206

    def wedge(a0, a1, r):
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        return f'M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z'
    da = math.radians(-48)
    dx, dy, dr = cx + 122 * k * math.cos(da), cy + 122 * k * math.sin(da), 50 * k
    ch = 12 * k
    defs = "".join([
        lin("jRing", [(0, "#5a5e6b"), (.5, "#2b2d36"), (1, "#121318")]),
        lin("jFace", [(0, "#3c3f4a"), (1, "#191a20")]),
        lin("jMetal", [(0, "#ffffff"), (.4, "#dfe2e8"), (.75, "#a9aeba"), (1, "#80858f")], 0, 0, 1, 1),
        lin("jCham", [(0, "#ffffff"), (.5, "#c9cdd6"), (1, "#6f7480")]),
        lin("jEdge", [(0, "#fff", .9), (.5, "#fff", .1), (1, "#fff", .35)]),
        rad("jDimple", [(0, "#6f7481"), (.6, "#b4b8c2"), (1, "#f4f5f8")], cx=.5, cy=.5, r=.75, fx=.3, fy=.2),
        lin("jDimEdge", [(0, "#3c4250", .7), (.5, "#3c4250", .1), (1, "#fff", 1)]),
        f'<clipPath id="jDisc"><circle cx="{cx}" cy="{cy}" r="{R2 - ch:.1f}"/></clipPath>',
        f'<clipPath id="jDimC"><circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr:.1f}"/></clipPath>',
        blur("jWs", 26, 30), blur("jB16", 16), blur("jB5", 5, 6), blur("jB6", 6),
    ])
    ring_art = f"""
<circle cx="{cx}" cy="{cy}" r="{R0}" fill="{shadow}" opacity="{shadow_op}" filter="url(#jWs)"/>
<circle cx="{cx}" cy="{cy}" r="{R0}" fill="url(#jRing)"/>
<circle cx="{cx}" cy="{cy}" r="{(R0 + R1) / 2}" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="{R0 - R1 - 4}" stroke-dasharray="5 7"/>
<circle cx="{cx}" cy="{cy}" r="{R0 - 1.5}" fill="none" stroke="url(#jEdge)" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{R1}" fill="url(#jFace)"/>
<circle cx="{cx}" cy="{cy}" r="{R1 - 1}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>""" if ring else ""
    dim = f"""
<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr:.1f}" fill="url(#jDimple)"/>
<g clip-path="url(#jDimC)"><circle cx="{dx:.1f}" cy="{dy + 12 * k:.1f}" r="{dr + 6:.1f}" fill="none" stroke="#1d2029" stroke-opacity=".55" stroke-width="16" filter="url(#jB6)"/></g>
<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr - 1.5:.1f}" fill="none" stroke="url(#jDimEdge)" stroke-width="3"/>""" if dimple else ""
    disc_art = f"""
<circle cx="{cx}" cy="{cy + 8}" r="{R2 + 4}" fill="#000" opacity=".6" filter="url(#jB5)"/>
<circle cx="{cx}" cy="{cy}" r="{R2}" fill="url(#jCham)"/>
<circle cx="{cx}" cy="{cy}" r="{R2 - ch:.1f}" fill="url(#jMetal)"/>
<g clip-path="url(#jDisc)">
  <g filter="url(#jB16)">
    <path d="{wedge(-74, -44, R2)}" fill="#fff" opacity=".95"/>
    <path d="{wedge(106, 136, R2)}" fill="#fff" opacity=".75"/>
    <path d="{wedge(6, 42, R2)}" fill="#3c4250" opacity=".38"/>
    <path d="{wedge(186, 222, R2)}" fill="#3c4250" opacity=".32"/>
  </g>
  {''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5"/>' for r in range(14, int(R2 - ch), 9))}
</g>
<circle cx="{cx}" cy="{cy}" r="{R2 - 1.5}" fill="none" stroke="url(#jEdge)" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{R2 - ch:.1f}" fill="none" stroke="#4a4f5c" stroke-opacity=".3" stroke-width="2"/>{dim}"""
    return defs, ring_art, disc_art


def v5():
    """Vermilion; big backlit play triangle set into the centre of the wheel."""
    cx, cy = 512, 512
    tdefs, bg = _tile("t5", _VERMILION)
    jd, ring, disc = _jog(cx, cy, 290, 268, 206, dimple=False)
    defs = tdefs + jd + lin("lit5", [(0, "#fffbe6"), (.5, "#ffc24d"), (1, "#ff7f1a")]) + blur("g5", 16) + blur("i5", 5, 5)
    s = 84
    art = f"""{ring}
{_sym("rew", cx - 237, cy, 19, "#f3f4f8", 4)}{_sym("ff", cx + 237, cy, 19, "#f3f4f8", 4)}
{_sym("stop", cx, cy + 237, 15, "#f3f4f8", 4)}
<rect x="{cx - 5}" y="{cy - 256}" width="10" height="36" rx="5" fill="#ffb347"/>
{disc}
<g transform="translate(0 4)">{_sym("play", cx, cy, s, "#ffffff", 34, 'opacity=".9"')}</g>
{_sym("play", cx, cy, s, "#22242c", 32)}
<g filter="url(#i5)" opacity=".9">{_sym("play", cx, cy, s, "#000", 20)}</g>
<g filter="url(#g5)" opacity=".85">{_sym("play", cx, cy, s, "#ff8a1f", 30)}</g>
<path d="M{cx - s * 1.72 / 2 + s * 1.72 / 9:.1f} {cy - s}L{cx + s * 1.72 / 2 + s * 1.72 / 9:.1f} {cy}L{cx - s * 1.72 / 2 + s * 1.72 / 9:.1f} {cy + s}Z" fill="url(#lit5)" stroke="url(#lit5)" stroke-width="12" stroke-linejoin="round"/>"""
    return doc(defs, bg, art, rim_top=.6, rim_bottom=.18)


def v6():
    """Deep teal; wide shuttle ring carrying four big illuminated transport symbols."""
    cx, cy = 512, 512
    R0, R1, R2 = 300, 282, 172
    tdefs, bg = _tile("t6", [(0, "#27aaa0"), (.5, "#0b6a76"), (1, "#042f42")], .26)
    jd, ring, disc = _jog(cx, cy, R0, R1, R2, shadow="#021c26", shadow_op=.7)
    defs = tdefs + jd + blur("g6", 9)
    rm, s = (R1 + R2) / 2, 31
    syms = [("play", cx, cy - rm, "#8dffbf"), ("ff", cx + rm, cy, "#ffffff"), ("rec", cx, cy + rm, "#ff5a4a"), ("rew", cx - rm, cy, "#ffffff")]
    glow = "".join(_sym(k, x, y, s, c, 8) for k, x, y, c in syms)
    lit = "".join(_sym(k, x, y, s, c, 6) for k, x, y, c in syms)
    seps = "".join(f'<path d="M{cx + (R2 + 22) * math.cos(math.radians(a)):.1f} {cy + (R2 + 22) * math.sin(math.radians(a)):.1f}L{cx + (R1 - 16) * math.cos(math.radians(a)):.1f} {cy + (R1 - 16) * math.sin(math.radians(a)):.1f}" stroke="#fff" stroke-opacity=".16" stroke-width="4" stroke-linecap="round"/>' for a in (45, 135, 225, 315))
    art = f"""{ring}{seps}
<g filter="url(#g6)" opacity=".75">{glow}</g>{lit}
{disc}"""
    return doc(defs, bg, art, rim_top=.55, rim_bottom=.16)


def v7():
    """Vermilion; a ring of film with colour frames wraps the wheel as a scrub track, with a playhead."""
    import colorsys
    cx, cy = 512, 520
    Rf0, Rf1, R2 = 304, 208, 182
    tdefs, bg = _tile("t7", _VERMILION)
    jd, _, disc = _jog(cx, cy, Rf0, Rf1, R2, ring=False)

    def pt(r, a):
        return f'{cx + r * math.cos(math.radians(a)):.1f} {cy + r * math.sin(math.radians(a)):.1f}'

    def sector(r0, r1, a0, a1):
        return f'M{pt(r1, a0)}A{r1} {r1} 0 0 1 {pt(r1, a1)}L{pt(r0, a1)}A{r0} {r0} 0 0 0 {pt(r0, a0)}Z'
    frames = ""
    for i in range(12):
        ac = -90 + i * 30
        r, g, b = colorsys.hls_to_rgb(((i * 30 + 200) % 360) / 360, .6, .92)
        c = f'#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}'
        frames += f'<path d="{sector(239, 277, ac - 11.4, ac + 11.4)}" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    holes = "".join(f'<rect x="-7" y="-5" width="14" height="10" rx="3.5" transform="translate({pt(r, a)}) rotate({a + 90})"/>'
                    for r in (220, 294) for a in [j * 7.5 + 3.75 for j in range(48)])
    defs = tdefs + jd + "".join([
        lin("film7", [(0, "#34343c"), (.5, "#17171b"), (1, "#060607")]),
        lin("gloss7", [(0, "#fff", .26), (.4, "#fff", 0), (1, "#000", .1)]),
        lin("hole7", [(0, "#c72c1c"), (1, "#780c14")], 0, cy - Rf0, 0, cy + Rf0, user=True),
        lin("ph7", [(0, "#ffffff"), (1, "#d9dce8")], 0, cy - 340, 0, cy - 190, user=True),
        blur("ps7", 7, 0),
    ])
    hx, hy = cx, cy - Rf0 - 22
    head = f'M{hx - 30} {hy - 18}H{hx + 30}V{hy + 6}L{hx} {hy + 36}L{hx - 30} {hy + 6}Z'
    art = f"""
<circle cx="{cx}" cy="{cy}" r="{Rf0}" fill="#4a0510" opacity=".65" filter="url(#jWs)"/>
<circle cx="{cx}" cy="{cy}" r="{Rf0}" fill="url(#film7)"/>
<g fill="url(#hole7)">{holes}</g>
{frames}
<circle cx="{cx}" cy="{cy}" r="258" fill="none" stroke="url(#gloss7)" stroke-width="46"/>
<circle cx="{cx}" cy="{cy}" r="{Rf0 - 1.5}" fill="none" stroke="url(#jEdge)" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{Rf1}" fill="url(#jFace)"/>
<circle cx="{cx}" cy="{cy}" r="{Rf1 - 1}" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>
{disc}
<g transform="translate(8 8)" opacity=".55" filter="url(#ps7)">
  <rect x="{cx - 7}" y="{cy - Rf0 - 8}" width="14" height="{Rf0 - Rf1 + 14}" rx="7" fill="#1a0206"/>
  <path d="{head}" fill="#1a0206" stroke="#1a0206" stroke-width="16" stroke-linejoin="round"/>
</g>
<rect x="{cx - 7}" y="{cy - Rf0 - 8}" width="14" height="{Rf0 - Rf1 + 14}" rx="7" fill="url(#ph7)"/>
<path d="{head}" fill="url(#ph7)" stroke="url(#ph7)" stroke-width="16" stroke-linejoin="round"/>"""
    return doc(defs, bg, art, rim_top=.6, rim_bottom=.18)


_SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc",
        "8": "abcdefg", "9": "abcdfg"}


def _digit(ch, x, y, w, h, t):
    seg = {"a": (x + t * .7, y, w - 1.4 * t, t), "g": (x + t * .7, y + h / 2 - t / 2, w - 1.4 * t, t),
           "d": (x + t * .7, y + h - t, w - 1.4 * t, t),
           "f": (x, y + t * .7, t, h / 2 - t), "b": (x + w - t, y + t * .7, t, h / 2 - t),
           "e": (x, y + h / 2 + t * .3, t, h / 2 - t), "c": (x + w - t, y + h / 2 + t * .3, t, h / 2 - t)}
    on, off = "", ""
    for k, (sx, sy, sw, sh) in seg.items():
        r = f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="{t * .28:.1f}"/>'
        if k in _SEG[ch]:
            on += r
        else:
            off += r
    return on, off


def v8():
    """Graphite control deck; timecode display above the wheel."""
    cx, cy = 512, 578
    R0, R1, R2 = 248, 230, 166
    tdefs, bg = _tile("t8", [(0, "#555a67"), (.5, "#2c2f39"), (1, "#14151a")], .2)
    jd, ring, disc = _jog(cx, cy, R0, R1, R2, shadow="#000", shadow_op=.7)
    dw, dh, t, gap = 50, 84, 11, 14
    x, y, on, off = 0, 0, "", ""
    for ch in "00:24:12":
        if ch == ":":
            on += f'<rect x="{x + 6}" y="{dh * .26:.1f}" width="{t}" height="{t}" rx="4"/><rect x="{x + 6}" y="{dh * .74 - t:.1f}" width="{t}" height="{t}" rx="4"/>'
            x += 12 + t + gap
        else:
            a, b = _digit(ch, x, y, dw, dh, t)
            on, off = on + a, off + b
            x += dw + gap
    tw = x - gap
    wx, wy, ww, wh = 512 - (tw + 92) / 2, 142, tw + 92, dh + 56
    defs = tdefs + jd + "".join([
        lin("lcd8", [(0, "#050506"), (1, "#1c1d22")]),
        lin("lcdE8", [(0, "#000", .9), (.5, "#000", .2), (1, "#fff", .45)]),
        lin("lcdG8", [(0, "#fff", .16), (.5, "#fff", 0)], 0, 0, .3, 1),
        blur("g8", 6),
    ])
    place = f'transform="translate({512 - tw / 2 + 4:.1f} {wy + 28}) skewX(-5)"'
    art = f"""
<rect x="{wx:.1f}" y="{wy + 5}" width="{ww:.1f}" height="{wh}" rx="34" fill="#fff" opacity=".2"/>
<rect x="{wx:.1f}" y="{wy}" width="{ww:.1f}" height="{wh}" rx="34" fill="url(#lcd8)"/>
<rect x="{wx + 1.5:.1f}" y="{wy + 1.5}" width="{ww - 3:.1f}" height="{wh - 3}" rx="32.5" fill="none" stroke="url(#lcdE8)" stroke-width="3"/>
<g {place} fill="#ffb23f" opacity=".1">{off}</g>
<g {place} fill="#ff9d1f" opacity=".8" filter="url(#g8)">{on}</g>
<g {place} fill="#ffd27a">{on}</g>
<rect x="{wx:.1f}" y="{wy}" width="{ww:.1f}" height="{wh}" rx="34" fill="url(#lcdG8)"/>
{ring}
{_sym("rew", cx - (R1 + R2) / 2, cy, 20, "#f3f4f8", 4)}{_sym("ff", cx + (R1 + R2) / 2, cy, 20, "#f3f4f8", 4)}
<rect x="{cx - 5}" y="{cy - R1 + 9}" width="10" height="{R1 - R2 - 18}" rx="5" fill="#ffb347"/>
{disc}"""
    return doc(defs, bg, art, rim_top=.45, rim_bottom=.14)


def v9():
    """Cream editing deck; the wheel above three chunky transport keys."""
    cx, cy = 512, 418
    R0, R1, R2 = 226, 208, 160
    tdefs, bg = _tile("t9", [(0, "#fffaf0"), (1, "#e4d9c4")], 0)
    jd, ring, disc = _jog(cx, cy, R0, R1, R2, shadow="#5a4a30", shadow_op=.5)
    kw, kh, kg, ky = 176, 108, 22, 694
    x0 = 512 - (3 * kw + 2 * kg) / 2
    defs = tdefs + jd + "".join([
        lin("kd9", [(0, "#565a66"), (1, "#2c2e37")]), lin("kr9", [(0, "#ffffff"), (1, "#f1ece0")]),
        lin("kg9", [(0, "#fff", .4), (.5, "#fff", .03), (1, "#000", .12)]),
        lin("ke9", [(0, "#fff", .7), (.5, "#fff", .08), (1, "#fff", .2)]),
        blur("ks9", 12, 14), blur("ki9", 2, 3),
    ])
    keys = ""
    for i, (kind, g, side, sc) in enumerate((("rew", "kd9", "#14151a", "#ffffff"), ("play", "kr9", "#b3a78e", "#ee3f24"), ("ff", "kd9", "#14151a", "#ffffff"))):
        x = x0 + i * (kw + kg)
        keys += f"""
<rect x="{x}" y="{ky + 10}" width="{kw}" height="{kh}" rx="30" fill="#4a3a20" opacity=".5" filter="url(#ks9)"/>
<rect x="{x}" y="{ky + 14}" width="{kw}" height="{kh}" rx="30" fill="{side}"/>
<rect x="{x}" y="{ky}" width="{kw}" height="{kh}" rx="30" fill="url(#{g})"/>
<rect x="{x}" y="{ky}" width="{kw}" height="{kh}" rx="30" fill="url(#kg9)"/>
<rect x="{x + 1.5}" y="{ky + 1.5}" width="{kw - 3}" height="{kh - 3}" rx="28.5" fill="none" stroke="url(#ke9)" stroke-width="3"/>
<g opacity="{.45 if sc == "#ffffff" else .18}" filter="url(#ki9)">{_sym(kind, x + kw / 2, ky + kh / 2, 26, "#000", 6)}</g>
{_sym(kind, x + kw / 2, ky + kh / 2, 26 if sc == "#ffffff" else 30, sc, 6)}"""
    art = f"""{ring}
<rect x="{cx - 5}" y="{cy - R1 + 8}" width="10" height="{R1 - R2 - 16}" rx="5" fill="#ff6a3d"/>
{disc}
{keys}"""
    return doc(defs, bg, art, rim_top=.9, rim_bottom=.1, rim_dark=.06)


def v10():
    """Vermilion; glowing scrub arc with a playhead around the wheel, play triangle inlaid in the centre."""
    cx, cy = 512, 512
    R0, R1, R2, Ra = 238, 220, 174, 288
    tdefs, bg = _tile("t10", _VERMILION)
    jd, ring, disc = _jog(cx, cy, R0, R1, R2, dimple=False)
    a1 = 128  # end of the played arc, degrees clockwise from 3 o'clock; it starts at 12 o'clock
    ex, ey = cx + Ra * math.cos(math.radians(a1)), cy + Ra * math.sin(math.radians(a1))
    arc = f'M{cx} {cy - Ra}A{Ra} {Ra} 0 1 1 {ex:.1f} {ey:.1f}'
    defs = tdefs + jd + "".join([
        lin("inl10", [(0, "#3a3d48"), (1, "#101116")]),
        lin("trk10", [(0, "#5a0710", .75), (1, "#5a0710", .45)]),
        rad("knob10", [(0, "#ffffff"), (.7, "#f1f2f6"), (1, "#c9ccd8")], fx=.35, fy=.3),
        blur("g10", 12), blur("ks10", 6, 6),
    ])
    s = 66
    art = f"""
<circle cx="{cx}" cy="{cy}" r="{Ra}" fill="none" stroke="url(#trk10)" stroke-width="28"/>
<circle cx="{cx}" cy="{cy + 2}" r="{Ra + 14}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>
<circle cx="{cx}" cy="{cy + 1}" r="{Ra - 14}" fill="none" stroke="#3a0308" stroke-opacity=".4" stroke-width="2"/>
<path d="{arc}" fill="none" stroke="#fff3d6" stroke-width="26" stroke-linecap="round" opacity=".75" filter="url(#g10)"/>
<path d="{arc}" fill="none" stroke="#ffffff" stroke-width="16" stroke-linecap="round"/>
{ring}
<rect x="{cx - 5}" y="{cy - R1 + 8}" width="10" height="{R1 - R2 - 16}" rx="5" fill="#ffb347"/>
{disc}
<g transform="translate(0 4)">{_sym("play", cx, cy, s, "#ffffff", 22, 'opacity=".9"')}</g>
{_sym("play", cx, cy, s, "url(#inl10)", 20)}
<circle cx="{ex:.1f}" cy="{ey:.1f}" r="30" fill="#3a0308" opacity=".6" filter="url(#ks10)"/>
<circle cx="{ex:.1f}" cy="{ey:.1f}" r="30" fill="url(#knob10)"/>
<circle cx="{ex:.1f}" cy="{ey:.1f}" r="28.5" fill="none" stroke="#fff" stroke-width="3"/>
<circle cx="{ex:.1f}" cy="{ey:.1f}" r="10" fill="#ec3a26"/>"""
    return doc(defs, bg, art, rim_top=.6, rim_bottom=.18)


# (label, function) in display order; the page shows them as "filmatte <n>", counting from START.
START = 9
VARIANTS = [("Edit deck keys", v9)]
