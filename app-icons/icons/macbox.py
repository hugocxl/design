"""macbox: icon concepts. Each variant returns a full 1024x1024 SVG string."""
import math  # noqa: F401
from lib import T, blur, lin, rad, doc  # noqa: F401


def v1():
    lx, rx_, cy = 322, 702, 512
    a, w = 118, 44  # d-pad arm half-length and half-width
    cross = (f"M{lx - w} {cy - a + 16}Q{lx - w} {cy - a} {lx - w + 16} {cy - a}H{lx + w - 16}Q{lx + w} {cy - a} {lx + w} {cy - a + 16}"
             f"V{cy - w}H{lx + a - 16}Q{lx + a} {cy - w} {lx + a} {cy - w + 16}V{cy + w - 16}Q{lx + a} {cy + w} {lx + a - 16} {cy + w}"
             f"H{lx + w}V{cy + a - 16}Q{lx + w} {cy + a} {lx + w - 16} {cy + a}H{lx - w + 16}Q{lx - w} {cy + a} {lx - w} {cy + a - 16}"
             f"V{cy + w}H{lx - a + 16}Q{lx - a} {cy + w} {lx - a} {cy + w - 16}V{cy - w + 16}Q{lx - a} {cy - w} {lx - a + 16} {cy - w}H{lx - w}Z")
    buttons = [(rx_, cy - 94, "y", "#ffe14a", "#ffb800", "#a86a00"), (rx_ + 94, cy, "r", "#ff8a7a", "#ff3b30", "#8e0a12"),
               (rx_, cy + 94, "g", "#8dfa9a", "#30d158", "#0a6a26"), (rx_ - 94, cy, "b", "#8ac4ff", "#2f86ff", "#0a3a9a")]
    bdefs = "".join(rad(f"b{n}", [(0, "#fff"), (.2, hi), (.6, mid), (1, lo)], fx=.36, fy=.28) for _, _, n, hi, mid, lo in buttons)
    bart = "".join(f"""
<circle cx="{x}" cy="{y + 10}" r="56" fill="#2c303a" opacity=".5" filter="url(#bShadow)"/>
<circle cx="{x}" cy="{y}" r="56" fill="url(#b{n})"/>
<circle cx="{x}" cy="{y}" r="54.500" fill="none" stroke="url(#bEdge)" stroke-width="3"/>
<ellipse cx="{x - 16}" cy="{y - 22}" rx="24" ry="13" transform="rotate(-30 {x - 16} {y - 22})" fill="#fff" opacity=".7" filter="url(#b4)"/>"""
                   for x, y, n, *_ in buttons)
    defs = "".join([
        lin("tile", [(0, "#f6f7f9"), (.5, "#d6d9df"), (1, "#a7abb6")]),
        rad("sheen", [(0, "#fff", .7), (1, "#fff", 0)], cx=.3, cy=0, r=.75),
        '<filter id="brushed" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".004 .9" numOctaves="2" seed="4"/>'
        '<feColorMatrix type="saturate" values="0"/></filter>',
        lin("well", [(0, "#8e929e"), (.5, "#c3c6ce"), (1, "#eceef1")]),
        lin("wellEdge", [(0, "#4a4e5a", .55), (.5, "#fff", 0), (1, "#fff", .95)]),
        lin("pad", [(0, "#4a4b53"), (.5, "#25262b"), (1, "#0d0d10")]),
        lin("padEdge", [(0, "#fff", .5), (.4, "#fff", .05), (1, "#fff", .12)]),
        rad("dimple", [(0, "#0a0a0c"), (.8, "#1d1e22"), (1, "#3c3d44")]),
        lin("bEdge", [(0, "#fff", .75), (.5, "#fff", 0), (1, "#fff", .3)]),
        bdefs,
        f'<clipPath id="wellL"><circle cx="{lx}" cy="{cy}" r="162"/></clipPath><clipPath id="wellR"><circle cx="{rx_}" cy="{cy}" r="162"/></clipPath>',
        blur("bShadow", 9), blur("b4", 4), blur("padShadow", 10, 12), blur("inner", 14, 16),
    ])
    bg = ('<rect width="1024" height="1024" fill="url(#tile)"/><rect width="1024" height="1024" filter="url(#brushed)" opacity=".16"/>'
          '<rect width="1024" height="1024" fill="url(#sheen)"/>')
    wells = "".join(f"""
<circle cx="{x}" cy="{cy}" r="162" fill="url(#well)"/>
<g clip-path="url(#{c})"><circle cx="{x}" cy="{cy}" r="170" fill="none" stroke="#2c303a" stroke-opacity=".45" stroke-width="20" filter="url(#inner)"/></g>
<circle cx="{x}" cy="{cy}" r="162" fill="none" stroke="url(#wellEdge)" stroke-width="4"/>""" for x, c in ((lx, "wellL"), (rx_, "wellR")))
    art = f"""{wells}
<path d="{cross}" fill="#1c1e26" opacity=".55" filter="url(#padShadow)"/>
<path d="{cross}" fill="url(#pad)"/>
<path d="{cross}" fill="none" stroke="url(#padEdge)" stroke-width="3"/>
<circle cx="{lx}" cy="{cy}" r="30" fill="url(#dimple)"/>
{bart}"""
    return doc(defs, bg, art, rim_top=1, rim_bottom=.1, rim_dark=.1)


def _poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def _rpoly(pts, r):
    """Closed polygon with rounded (quadratic) corners."""
    n, d = len(pts), []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]

        def toward(a, b):
            dx, dy = b[0] - a[0], b[1] - a[1]
            ln = math.hypot(dx, dy)
            k = min(r, ln / 2) / ln
            return a[0] + dx * k, a[1] + dy * k
        a, b = toward(p1, p0), toward(p1, p2)
        d.append(f"{'M' if i == 0 else 'L'}{a[0]:.1f} {a[1]:.1f}Q{p1[0]:.1f} {p1[1]:.1f} {b[0]:.1f} {b[1]:.1f}")
    return "".join(d) + "Z"


def v2():
    """Arcade joystick: glossy red ball, chrome shaft, black base, on arcade yellow."""
    bx, by, brx, bry, bth = 512, 672, 252, 98, 42
    kx, ky, r = 552, 340, 130
    capy = by - 60
    sy0 = capy
    L = math.hypot(kx - bx, sy0 - ky)
    ang = math.degrees(math.atan2(kx - bx, sy0 - ky))
    dome = (f"M{bx - 122} {by - 2}C{bx - 118} {by - 34} {bx - 80} {by - 50} {bx - 52} {capy}A52 21 0 0 1 {bx + 52} {capy}"
            f"C{bx + 80} {by - 50} {bx + 118} {by - 34} {bx + 122} {by - 2}A122 49 0 0 1 {bx - 122} {by - 2}Z")
    defs = "".join([
        lin("tile", [(0, "#ffe04a"), (.5, "#ffc61a"), (1, "#fb9706")]),
        rad("sheen", [(0, "#fff", .5), (1, "#fff", 0)], cx=.25, cy=0, r=.7),
        rad("spot", [(0, "#fff3a6", .3), (1, "#fff3a6", 0)], cx=.5, cy=.4, r=.42),
        lin("side", [(0, "#060607"), (.16, "#4a4c56"), (.34, "#1b1c21"), (.7, "#0c0c0f"), (1, "#000")], x2=1, y2=0),
        lin("chrome", [(0, "#7d818c"), (.16, "#ffffff"), (.36, "#aeb2bc"), (.55, "#5a5e69"), (.78, "#eef0f3"), (1, "#7d818c")], x2=1, y2=0),
        lin("top", [(0, "#5d5f6b"), (.55, "#292a31"), (1, "#131317")], x1=.15, x2=.85),
        lin("domeG", [(0, "#101013"), (.2, "#8a8d99"), (.36, "#34353d"), (.72, "#131316"), (.92, "#2b2c33"), (1, "#050506")], x2=1, y2=0),
        lin("domeV", [(0, "#000", 0), (1, "#000", .5)]),
        lin("shaft", [(0, "#5d616c"), (.14, "#f2f4f7"), (.3, "#ffffff"), (.46, "#a2a6b0"), (.64, "#474b55"), (.82, "#c3c6ce"), (1, "#5a5e68")], x2=1, y2=0),
        lin("shaftSh", [(0, "#2a0004", .8), (.28, "#000", .2), (.5, "#000", 0), (.88, "#000", 0), (1, "#000", .5)]),
        rad("ball", [(0, "#ffc2b5"), (.14, "#ff6a58"), (.5, "#ee1c22"), (.82, "#a80010"), (1, "#6a0009")], fx=.34, fy=.27),
        lin("ballEdge", [(0, "#fff", .6), (.4, "#fff", 0), (1, "#ffb86b", .35)]),
        f'<clipPath id="ballC"><circle cx="{kx}" cy="{ky}" r="{r}"/></clipPath>',
        f'<clipPath id="topC"><ellipse cx="{bx}" cy="{by}" rx="{brx - 18}" ry="{bry - 8}"/></clipPath>',
        f'<clipPath id="domeC"><path d="{dome}"/></clipPath>',
        blur("gs", 24), blur("b6", 6), blur("b12", 12), blur("b9", 9), blur("b2", 2),
    ])
    bg = ('<rect width="1024" height="1024" fill="url(#tile)"/><rect width="1024" height="1024" fill="url(#spot)"/>'
          '<rect width="1024" height="1024" fill="url(#sheen)"/>')
    screws = "".join(f"""
<ellipse cx="{x}" cy="{by + 7}" rx="15" ry="6.5" fill="#000" opacity=".5"/>
<ellipse cx="{x}" cy="{by + 5}" rx="15" ry="6.5" fill="url(#chrome)"/>
<path d="M{x - 9} {by + 3}L{x + 9} {by + 7}" stroke="#3a3d46" stroke-width="2.500" stroke-linecap="round"/>""" for x in (bx - 186, bx + 186))
    art = f"""
<ellipse cx="{bx + 30}" cy="{by + bth + 44}" rx="{brx + 24}" ry="{bry + 8}" fill="#8a3c00" opacity=".6" filter="url(#gs)"/>
<ellipse cx="{bx + 4}" cy="{by + bth + 10}" rx="{brx + 2}" ry="{bry + 2}" fill="#5a2600" opacity=".7" filter="url(#b6)"/>
<path d="M{bx - brx} {by}V{by + bth}A{brx} {bry} 0 0 0 {bx + brx} {by + bth}V{by}Z" fill="url(#side)"/>
<ellipse cx="{bx}" cy="{by}" rx="{brx}" ry="{bry}" fill="url(#chrome)"/>
<ellipse cx="{bx}" cy="{by}" rx="{brx - 1.5}" ry="{bry - 1.5}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>
<ellipse cx="{bx}" cy="{by}" rx="{brx - 18}" ry="{bry - 8}" fill="url(#top)"/>
<g clip-path="url(#topC)">
<ellipse cx="{bx - 70}" cy="{by - 62}" rx="210" ry="56" fill="#fff" opacity=".2" filter="url(#b12)"/>
<ellipse cx="{bx}" cy="{by + 2}" rx="186" ry="72" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="3"/>
<ellipse cx="{bx}" cy="{by + 4}" rx="186" ry="72" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="2"/>
<ellipse cx="{bx + 110}" cy="{by + 30}" rx="180" ry="48" fill="#000" opacity=".62" filter="url(#b12)"/>
</g>
<ellipse cx="{bx}" cy="{by}" rx="{brx - 18}" ry="{bry - 8}" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="3"/>
{screws}
<path d="{dome}" fill="url(#domeG)"/>
<g clip-path="url(#domeC)">
<rect x="{bx - 130}" y="{capy - 20}" width="260" height="130" fill="url(#domeV)"/>
<ellipse cx="{bx - 52}" cy="{by - 34}" rx="34" ry="13" transform="rotate(-24 {bx - 52} {by - 34})" fill="#fff" opacity=".5" filter="url(#b6)"/>
</g>
<path d="M{bx - 122} {by - 2}A122 49 0 0 0 {bx + 122} {by - 2}" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="3"/>
<ellipse cx="{bx}" cy="{capy}" rx="52" ry="21" fill="url(#chrome)"/>
<ellipse cx="{bx}" cy="{capy}" rx="51" ry="20" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1.500"/>
<ellipse cx="{bx}" cy="{capy}" rx="40" ry="15.500" fill="#08080a"/>
<g transform="translate({bx} {sy0}) rotate({ang:.2f})">
<rect x="-25" y="{-L:.1f}" width="50" height="{L:.1f}" fill="url(#shaft)"/>
<ellipse cx="0" cy="0" rx="25" ry="9.500" fill="url(#shaft)"/>
<rect x="-25" y="{-L:.1f}" width="50" height="{L + 9:.1f}" fill="url(#shaftSh)"/>
</g>
<circle cx="{kx}" cy="{ky}" r="{r}" fill="url(#ball)"/>
<g clip-path="url(#ballC)">
<ellipse cx="{kx + 14}" cy="{ky + r - 2}" rx="{r * .8:.0f}" ry="26" fill="#ffa23c" opacity=".6" filter="url(#b9)"/>
<ellipse cx="{kx - 42}" cy="{ky - 60}" rx="60" ry="34" transform="rotate(-32 {kx - 42} {ky - 60})" fill="#fff" opacity=".8" filter="url(#b9)"/>
<ellipse cx="{kx - 52}" cy="{ky - 70}" rx="28" ry="14" transform="rotate(-32 {kx - 52} {ky - 70})" fill="#fff" opacity=".95" filter="url(#b2)"/>
</g>
<circle cx="{kx}" cy="{ky}" r="{r - 1.5}" fill="none" stroke="url(#ballEdge)" stroke-width="3"/>"""
    return doc(defs, bg, art, rim_top=.9, rim_bottom=.2)


def v3():
    """Glass cube with a glowing 3D d-pad floating inside, on midnight indigo."""
    cx, cy, a = 512, 502, 372
    h = a / 2
    ph = math.radians(27)
    kx, ky, kz = math.sqrt(.5), math.sqrt(.5) * math.sin(ph), math.cos(ph)

    def P(x, y, z):
        return (cx + (x - y) * kx, cy + (x + y) * ky - z * kz)

    TB, TR, TF, TL = P(-h, -h, h), P(h, -h, h), P(h, h, h), P(-h, h, h)
    BB, BR, BF, BL = P(-h, -h, -h), P(h, -h, -h), P(h, h, -h), P(-h, h, -h)
    hexd = _rpoly([TB, TR, BR, BF, BL, TL], 28)

    def ln(p, q, cut=0, **kw):
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        q = (p[0] + (q[0] - p[0]) * (1 - cut / d), p[1] + (q[1] - p[1]) * (1 - cut / d))
        attrs = "".join(f' {k.replace("_", "-")}="{v}"' for k, v in kw.items())
        return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" fill="none" stroke-linecap="round"{attrs}/>'

    # d-pad prism lying flat, turned 45 degrees so its arms read as a plus on screen
    Lh, w, t, zc = 166, 58, 64, -50
    zt, zb = zc + t / 2, zc - t / 2
    q2 = math.sqrt(.5)

    def R(x, y):
        return ((x - y) * q2, (x + y) * q2)

    base = [(-w, -Lh), (w, -Lh), (w, -w), (Lh, -w), (Lh, w), (w, w), (w, Lh), (-w, Lh), (-w, w), (-Lh, w), (-Lh, -w), (-w, -w)]
    pts = [R(x, y) for x, y in base]
    sides = []
    for i in range(12):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % 12]
        nx, ny = y1 - y0, -(x1 - x0)
        if nx + ny > 1e-6:
            sides.append((x0 + x1 + y0 + y1, [P(x0, y0, zt), P(x1, y1, zt), P(x1, y1, zb), P(x0, y0, zb)]))
    sides.sort(key=lambda s: s[0])
    side_svg = "".join(f'<path d="{_poly(q)}" fill="url(#padSide)" stroke="#d81fa6" stroke-width="8" stroke-linejoin="round"/>' for _, q in sides)
    top = _poly([P(x, y, zt) for x, y in pts])
    sil = _poly([P(x, y, zc) for x, y in pts])
    arrows = ""
    for rx_, ry_ in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        tri = [(Lh - 22, 0), (Lh - 68, -31), (Lh - 68, 31)]
        tri = [R(x * rx_ - y * ry_, x * ry_ + y * rx_) for x, y in tri]
        arrows += f'<path d="{_poly([P(x, y, zt) for x, y in tri])}" fill="#ea1f95" stroke="#ea1f95" stroke-width="6" stroke-linejoin="round"/>'
    c0 = P(0, 0, zt)
    fl = P(0, 0, -h)

    def face(o, u, v, pts_uv):
        return [(o[0] + (u[0] - o[0]) * s + (v[0] - o[0]) * q, o[1] + (u[1] - o[1]) * s + (v[1] - o[1]) * q) for s, q in pts_uv]

    streak1 = _poly(face(TL, TF, BL, [(.10, 0), (.34, 0), (.12, 1), (0, 1), (0, .45)]))
    streak2 = _poly(face(TL, TF, BL, [(.44, 0), (.52, 0), (.30, 1), (.22, 1)]))
    streak3 = _poly(face(TF, TR, BF, [(.64, 0), (.86, 0), (.64, 1), (.42, 1)]))
    y0, y1 = TB[1], BF[1]
    defs = "".join([
        lin("tile", [(0, "#4a3fd0"), (.5, "#2a1f86"), (1, "#0f0a3c")]),
        rad("halo", [(0, "#ff5cc0", .5), (.5, "#8a4bff", .22), (1, "#8a4bff", 0)], cx=.5, cy=.54, r=.5),
        rad("sheen", [(0, "#b9b4ff", .35), (1, "#b9b4ff", 0)], cx=.25, cy=0, r=.7),
        rad("floor", [(0, "#ffb3e4", .95), (.45, "#ff4fb4", .45), (1, "#b04bff", .08)]),
        lin("fTop", [(0, "#fff", .46), (1, "#e6dcff", .14)]),
        lin("fLeft", [(0, "#fff", .17), (1, "#d6c8ff", .02)]),
        lin("fRight", [(0, "#0a0630", .26), (1, "#0a0630", .08)]),
        lin("hexEdge", [(0, "#fff", .95), (.5, "#e4dcff", .6), (1, "#ff8fd6", .9)]),
        lin("vEdge", [(0, "#fff", .95), (1, "#ffb0e2", .75)], x1=0, y1=TF[1], x2=0, y2=BF[1], user=True),
        lin("padTop", [(0, "#ffffff"), (.45, "#ffe3f5"), (1, "#ff9fda")]),
        lin("padSide", [(0, "#ff4aa8"), (1, "#a814c0")]),
        f'<clipPath id="hexC"><path d="{hexd}"/></clipPath>',
        blur("b40", 40), blur("b22", 22), blur("b12", 12), blur("b4", 4),
    ])
    bg = ('<rect width="1024" height="1024" fill="url(#tile)"/><rect width="1024" height="1024" fill="url(#halo)"/>'
          '<rect width="1024" height="1024" fill="url(#sheen)"/>')
    art = f"""
<ellipse cx="{cx}" cy="{BF[1] + 6:.0f}" rx="262" ry="66" fill="#04031c" opacity=".85" filter="url(#b22)"/>
<ellipse cx="{cx}" cy="{BF[1] - 4:.0f}" rx="190" ry="34" fill="#ff4fb4" opacity=".55" filter="url(#b22)"/>
<path d="{hexd}" fill="#100b40" opacity=".6"/>
<g clip-path="url(#hexC)">
<path d="{_poly([BB, BR, BF, BL])}" fill="url(#floor)"/>
<path d="{_poly([TB, TL, BL, BB])}" fill="#fff" opacity=".05"/>
<path d="{_poly([TB, TR, BR, BB])}" fill="#fff" opacity=".10"/>
{ln(BB, TB, stroke="#e0d4ff", stroke_opacity=".4", stroke_width="3")}
{ln(BB, BR, stroke="#e0d4ff", stroke_opacity=".4", stroke_width="3")}
{ln(BB, BL, stroke="#e0d4ff", stroke_opacity=".4", stroke_width="3")}
<ellipse cx="{fl[0]:.0f}" cy="{fl[1]:.0f}" rx="170" ry="66" fill="#ffc4ea" opacity=".75" filter="url(#b22)"/>
<path d="{sil}" fill="#ff3fb0" opacity=".95" filter="url(#b40)"/>
</g>
{side_svg}
<path d="{top}" fill="url(#padTop)" stroke="#fff0fa" stroke-width="8" stroke-linejoin="round"/>
{arrows}
<ellipse cx="{c0[0]:.1f}" cy="{c0[1]:.1f}" rx="40" ry="{40 * math.sin(ph):.1f}" fill="#ea1f95"/>
<ellipse cx="{c0[0]:.1f}" cy="{c0[1] + 2.500:.1f}" rx="40" ry="{40 * math.sin(ph):.1f}" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="2.500"/>
<path d="{sil}" fill="#ff8fd6" opacity=".3" filter="url(#b12)"/>
<g clip-path="url(#hexC)">
<path d="{_poly([TB, TR, TF, TL])}" fill="url(#fTop)"/>
<path d="{_poly([TL, TF, BF, BL])}" fill="url(#fLeft)"/>
<path d="{_poly([TF, TR, BR, BF])}" fill="url(#fRight)"/>
<path d="{streak1}" fill="#fff" opacity=".15"/>
<path d="{streak2}" fill="#fff" opacity=".09"/>
<path d="{streak3}" fill="#fff" opacity=".07"/>
{ln(TF, BF, stroke="#fff", stroke_opacity=".3", stroke_width="14", filter="url(#b4)")}
{ln(TF, TL, stroke="#fff", stroke_opacity=".35", stroke_width="14", filter="url(#b4)")}
{ln(TF, TR, stroke="#fff", stroke_opacity=".35", stroke_width="14", filter="url(#b4)")}
<path d="{hexd}" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="3" transform="translate({cx} {cy}) scale(.955) translate({-cx} {-cy})"/>
</g>
{ln(TF, BF, cut=6, stroke="url(#vEdge)", stroke_width="4")}
{ln(TF, TL, cut=9, stroke="#fff", stroke_opacity=".92", stroke_width="4")}
{ln(TF, TR, cut=9, stroke="#fff", stroke_opacity=".92", stroke_width="4")}
<path d="{hexd}" fill="none" stroke="url(#hexEdge)" stroke-width="5"/>
<circle cx="{TF[0]:.1f}" cy="{TF[1]:.1f}" r="15" fill="#fff" opacity=".9" filter="url(#b4)"/>
<ellipse cx="{(TB[0] + TL[0]) / 2 + 34:.1f}" cy="{(TB[1] + TL[1]) / 2 + 24:.1f}" rx="92" ry="13" transform="rotate(-{math.degrees(math.atan2(TL[1] - TB[1], TB[0] - TL[0])):.1f} {(TB[0] + TL[0]) / 2 + 34:.1f} {(TB[1] + TL[1]) / 2 + 24:.1f})" fill="#fff" opacity=".6" filter="url(#b4)"/>"""
    return doc(defs, bg, art, rim_top=.5, rim_bottom=.2)


def v4():
    """Chunky grey game cartridge with a pixel-heart label, on violet."""
    body = ("M-180 -250H180Q210 -250 210 -220V162Q210 176 197 176Q184 176 184 190V230Q184 250 164 250H-164Q-184 250 -184 230"
            "V190Q-184 176 -197 176Q-210 176 -210 162V-220Q-210 -250 -180 -250Z")
    depth = 32
    sweep = "".join(f'<path d="{body}" transform="translate(0 {k})" fill="url(#sideG)"/>' for k in range(depth, 0, -3))
    # pixel heart with outline
    rows = [".XX.XX.", "XXXXXXX", "XXXXXXX", ".XXXXX.", "..XXX..", "...X..."]
    fillc = {(c + 1, r + 1) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "X"}
    outl = {(c + dc, r + dr) for c, r in fillc for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))} - fillc
    px = 28
    ox, oy = -px * 9 / 2, -25 - px * 8 / 2

    def cell(c, r, fill, extra=""):
        return f'<rect x="{ox + c * px:.1f}" y="{oy + r * px:.1f}" width="{px + .6}" height="{px + .6}" fill="{fill}"{extra}/>'

    hshadow = "".join(cell(c, r, "#8a3200", ' opacity=".35" transform="translate(7 9)"') for c, r in sorted(outl | fillc))
    heart = "".join(cell(c, r, "#3a0a2e") for c, r in sorted(outl))
    heart += "".join(cell(c, r, "url(#heartG)") for c, r in sorted(fillc))
    heart += "".join(cell(c, r, "#b8002c", ' opacity=".5"') for c, r in ((7, 2), (7, 3), (6, 4), (5, 5), (4, 6)))
    heart += "".join(cell(c, r, "#fff", ' opacity=".95"') for c, r in ((2, 2), (2, 3), (3, 2)))

    def star(x, y, s, col="#fff"):
        return (f'<rect x="{x - s / 2}" y="{y - s * 1.5}" width="{s}" height="{s * 3}" fill="{col}"/>'
                f'<rect x="{x - s * 1.5}" y="{y - s / 2}" width="{s * 3}" height="{s}" fill="{col}"/>')

    stars = star(-132, -118, 9) + star(130, 62, 9) + star(134, -98, 6, "#fffbe0") + star(-136, 50, 6, "#fffbe0")
    grooves = "".join(f'<rect x="-150" y="{y}" width="300" height="9" rx="4.500" fill="url(#grooveG)"/>'
                      f'<rect x="-148" y="{y + 9}" width="296" height="2.500" rx="1.250" fill="#fff" opacity=".85"/>' for y in (-228, -206))
    pins = "".join(f'<rect x="{-135 + i * 25.500:.1f}" y="205" width="15" height="29" rx="2" fill="url(#gold)"/>' for i in range(11))
    defs = "".join([
        lin("tile", [(0, "#b896ff"), (.5, "#7d48f2"), (1, "#4a1fa8")]),
        rad("sheen", [(0, "#fff", .5), (1, "#fff", 0)], cx=.25, cy=0, r=.8),
        lin("bodyG", [(0, "#fafbfc"), (.5, "#e2e4ea"), (1, "#c6c9d3")]),
        lin("sideG", [(0, "#9da1af"), (.5, "#7f8392"), (1, "#5e6171")], x2=1, y2=0),
        lin("bodyEdge", [(0, "#fff", 1), (.3, "#fff", .3), (1, "#fff", 0)]),
        lin("grooveG", [(0, "#8b8f9c"), (1, "#b9bcc6")]),
        lin("recess", [(0, "#868a99"), (.3, "#b5b8c3"), (1, "#fbfbfd")]),
        lin("labelG", [(0, "#ffe873"), (.55, "#ffc02e"), (1, "#ff8a1f")]),
        lin("heartG", [(0, "#ff7384"), (1, "#f0143c")], y1=oy + px, y2=oy + 7 * px, user=True),
        rad("gloss", [(0, "#fff", .55), (1, "#fff", 0)], cx=.15, cy=0, r=.8),
        lin("gold", [(0, "#fff0ad"), (.5, "#efbc3f"), (1, "#a8721a")]),
        lin("slotG", [(0, "#101116"), (1, "#30323c")]),
        '<clipPath id="labelC"><rect x="-166" y="-166" width="332" height="282" rx="18"/></clipPath>',
        blur("cs", 30), blur("b10", 10), blur("b5", 5),
    ])
    bg = '<rect width="1024" height="1024" fill="url(#tile)"/><rect width="1024" height="1024" fill="url(#sheen)"/>'
    art = f"""
<g transform="translate(512 498) rotate(-8)">
<path d="{body}" transform="translate(26 {depth + 46})" fill="#16053f" opacity=".6" filter="url(#cs)"/>
<path d="{body}" transform="translate(6 {depth + 6})" fill="#16053f" opacity=".55" filter="url(#b10)"/>
{sweep}
<path d="{body}" fill="url(#bodyG)"/>
<path d="{body}" fill="none" stroke="url(#bodyEdge)" stroke-width="3"/>
{grooves}
<rect x="-174" y="-174" width="348" height="298" rx="24" fill="url(#recess)"/>
<rect x="-166" y="-166" width="332" height="282" rx="18" fill="url(#labelG)"/>
<g clip-path="url(#labelC)">
<rect x="-166" y="-166" width="332" height="282" fill="url(#gloss)"/>
{stars}
{hshadow}
{heart}
<rect x="-176" y="-188" width="352" height="30" fill="#5a2a00" opacity=".5" filter="url(#b5)"/>
</g>
<rect x="-166" y="-166" width="332" height="282" rx="18" fill="none" stroke="#7a3a00" stroke-opacity=".35" stroke-width="2"/>
<path d="M-22 143H22L0 165Z" fill="#a4a8b5" stroke="#a4a8b5" stroke-width="5" stroke-linejoin="round"/>
<rect x="-150" y="196" width="300" height="42" rx="7" fill="url(#slotG)"/>
{pins}
<rect x="-150" y="196" width="300" height="13" rx="6" fill="#000" opacity=".5"/>
<rect x="-148" y="238.500" width="296" height="2.500" rx="1.250" fill="#fff" opacity=".85"/>
</g>"""
    return doc(defs, bg, art, rim_top=.7, rim_bottom=.2)


# (label, function) in display order; the page shows them as "macbox 1", "macbox 2", ...
START = 4
VARIANTS = [("Game cartridge", v4)]
