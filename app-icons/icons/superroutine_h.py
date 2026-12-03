"""superroutine: style round, set h."""
import math  # noqa: F401
import random
from lib import T, blur, lin, rad, doc  # noqa: F401

APP = "superroutine"


# ---------------------------------------------------------------- shared geometry helpers

def _smooth(pts, closed=False):
    """A Catmull-Rom spline through pts, written as cubic beziers."""
    n = len(pts)

    def p(i):
        return pts[i % n] if closed else pts[max(0, min(n - 1, i))]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = p(i - 1), p(i), p(i + 1), p(i + 2)
        d += (f"C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} "
              f"{p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return d + ("Z" if closed else "")


def _blob(cx, cy, rx, ry, rng, n=12, jit=.1, power=2.0):
    """A closed, hand-shaped blob: a (super)ellipse whose radius wanders."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + rng.uniform(-jit, jit)
        c, s = math.cos(t), math.sin(t)
        pts.append((cx + rx * k * math.copysign(abs(c) ** (2 / power), c),
                    cy + ry * k * math.copysign(abs(s) ** (2 / power), s)))
    return _smooth(pts, closed=True)


def _stroke_poly(pts, w):
    """The outline of a polyline of width w, with mitred joins and butt caps, as a list of points."""
    h, n = w / 2, len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        def unit(a, b):
            dx, dy = b[0] - a[0], b[1] - a[1]
            ln = math.hypot(dx, dy)
            return dx / ln, dy / ln
        if i == 0:
            d = unit(pts[0], pts[1])
            nx, ny, m = -d[1], d[0], 1
        elif i == n - 1:
            d = unit(pts[-2], pts[-1])
            nx, ny, m = -d[1], d[0], 1
        else:
            d0, d1 = unit(pts[i - 1], pts[i]), unit(pts[i], pts[i + 1])
            n0 = (-d0[1], d0[0])
            mx, my = n0[0] - d1[1], n0[1] + d1[0]
            ml = math.hypot(mx, my)
            nx, ny = mx / ml, my / ml
            m = 1 / (nx * n0[0] + ny * n0[1])
        left.append((x + nx * h * m, y + ny * h * m))
        right.append((x - nx * h * m, y - ny * h * m))
    return left + right[::-1]


def _poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def _grain(fid, freq, seed, rgb, k, b, octaves=2):
    """A speckle overlay: noise turned into alpha (alpha = k * noise + b) in one flat colour."""
    r, g, bl = rgb
    return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="90" y="90" width="844" height="844" color-interpolation-filters="sRGB">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{octaves}" seed="{seed}"/>'
            f'<feColorMatrix type="matrix" values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {bl}  0 0 0 {k} {b}"/></filter>')


# ---------------------------------------------------------------- 49: ink and watercolour

def _wc(fid, seed, disp=40, freq=.008, edge=6, dark=.7, gran=.4, soft=1.6):
    """Watercolour wash: wobbly bleeding edge, pigment pooled darker along the rim, granulation inside."""
    return f"""<filter id="{fid}" filterUnits="userSpaceOnUse" x="60" y="60" width="904" height="904" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="{disp}" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feGaussianBlur in="d" stdDeviation="{soft}" result="b"/>
<feMorphology in="b" operator="erode" radius="{edge}" result="e"/>
<feGaussianBlur in="e" stdDeviation="{edge * .8}" result="eb"/>
<feComposite in="b" in2="eb" operator="out" result="ring"/>
<feColorMatrix in="ring" type="matrix" values="{dark} 0 0 0 0  0 {dark} 0 0 0  0 0 {dark} 0 0  0 0 0 .85 0" result="ringD"/>
<feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="4" seed="{seed + 11}" result="g"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {-gran * 4} {1 + gran * 1.6}" result="gm"/>
<feComposite in="b" in2="gm" operator="in" result="wash"/>
<feMerge><feMergeNode in="wash"/><feMergeNode in="ringD"/></feMerge>
</filter>"""


def a():
    """A calm, sleepy sun drawn in wobbly ink, painted loosely in watercolour on cream paper."""
    rng = random.Random(7)
    cx, cy, r = 512, 522, 170
    ink = "#2b2430"
    defs = f"""
<filter id="aPaper" filterUnits="userSpaceOnUse" x="90" y="90" width="844" height="844" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".16" numOctaves="4" seed="7" result="n"/>
<feDiffuseLighting in="n" surfaceScale=".75" diffuseConstant="1.1" lighting-color="#fff" result="l"><feDistantLight azimuth="225" elevation="64"/></feDiffuseLighting>
<feFlood flood-color="#f8efdb" result="c"/>
<feComposite in="l" in2="c" operator="arithmetic" k1="1" k2="0" k3="0" k4="0"/>
</filter>
{_wc("aSky", 3, disp=56, edge=7, dark=.74, gran=.45)}
{_wc("aSky2", 21, disp=70, edge=5, dark=.8, gran=.5, soft=5)}
{_wc("aSun", 5, disp=30, edge=7, dark=.78, gran=.3)}
{_wc("aDab", 9, disp=16, freq=.03, edge=3, dark=.75, gran=.3)}
<filter id="aInk" filterUnits="userSpaceOnUse" x="60" y="60" width="904" height="904">
<feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="2" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G"/>
</filter>
{blur("aWet", 26)}
{_grain("aGrainD", .8, 4, (.25, .18, .1), .4, -.15)}
{_grain("aGrainL", .6, 9, (1, .98, .92), .5, -.21)}
<mask id="aHalo"><rect width="1024" height="1024" fill="#fff"/>
<path d="{_blob(cx + 4, cy + 2, 224, 220, rng, n=12, jit=.035)}" fill="#000"/></mask>
"""
    paper = '<rect x="90" y="90" width="844" height="844" filter="url(#aPaper)"/>'

    # Sky: a loose blue wash that stops short of the paper's edge and leaves a gap of bare paper round the sun.
    sky_d = _blob(512, 512, 352, 348, rng, n=18, jit=.055, power=4.2)
    sky2_d = _blob(390, 330, 250, 170, rng, n=10, jit=.2)
    sky3_d = _blob(690, 760, 210, 120, rng, n=10, jit=.2)
    sky = (f'<g filter="url(#aSky)"><g mask="url(#aHalo)"><path d="{sky_d}" fill="#86b9d2" fill-opacity=".8"/></g></g>'
           f'<g filter="url(#aSky2)"><g mask="url(#aHalo)"><path d="{sky2_d}" fill="#4f8fbf" fill-opacity=".42"/>'
           f'<path d="{sky3_d}" fill="#6aa9b8" fill-opacity=".4"/></g></g>')

    # Sun body: the yellow wash sits a little off the ink circle, so it bleeds out on one side and misses on the other.
    body_d = _blob(cx + 13, cy + 10, r + 12, r + 9, rng, n=12, jit=.05)
    sun = (f'<g filter="url(#aSun)"><path d="{body_d}" fill="#fbc93f" fill-opacity=".93"/></g>'
           f'<clipPath id="aBodyClip"><path d="{_blob(cx + 10, cy + 8, r + 16, r + 13, rng, n=12, jit=.03)}"/></clipPath>'
           f'<g clip-path="url(#aBodyClip)">'
           f'<ellipse cx="{cx + 62}" cy="{cy + 78}" rx="118" ry="96" fill="#f0792b" fill-opacity=".6" filter="url(#aWet)"/>'
           f'<ellipse cx="{cx - 62}" cy="{cy - 78}" rx="70" ry="52" fill="#fff6c9" fill-opacity=".6" filter="url(#aWet)"/></g>')
    cheeks = (f'<g filter="url(#aDab)">'
              f'<path d="{_blob(cx - 104, cy + 44, 34, 27, rng, n=8, jit=.12)}" fill="#e9566f" fill-opacity=".62"/>'
              f'<path d="{_blob(cx + 108, cy + 40, 33, 28, rng, n=8, jit=.12)}" fill="#e9566f" fill-opacity=".62"/></g>')

    # Ink: a circle that overshoots its own start, rays of uneven length, a sleepy face.
    pts, n, a0 = [], 44, math.radians(-128)
    ph = [rng.uniform(0, 6.28) for _ in range(3)]
    for i in range(n + 1):
        t = i / n
        ang = a0 + 2 * math.pi * 1.07 * t
        rr = r * (.985 + .045 * t + .016 * math.sin(2 * ang + ph[0]) + .012 * math.sin(3 * ang + ph[1]))
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    # A second, thinner pass over parts of the line: the pen pressing harder here and there.
    circle = (f'<path d="{_smooth(pts)}" stroke-width="11"/>'
              f'<path d="{_smooth(pts)}" stroke-width="8" stroke-dasharray="230 190 150 260" transform="translate(2.5 2.5)"/>')
    rays = ""
    nr = 11
    for i in range(nr):
        ang = math.radians(-90 + 360 * i / nr + rng.uniform(-4, 4))
        r0, r1 = 240 + rng.uniform(-5, 6), 294 + rng.uniform(-12, 18)
        bend = rng.uniform(-9, 9)
        x0, y0 = cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        mx, my = (x0 + x1) / 2 - bend * math.sin(ang), (y0 + y1) / 2 + bend * math.cos(ang)
        # Each ray is a flick: pressed down near the sun, lifting off to a thin tip.
        w0, w1 = rng.uniform(14, 17), rng.uniform(5, 7)
        side_a, side_b = [], []
        for j in range(7):
            t = j / 6
            qx = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1
            qy = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1
            tx, ty = 2 * (1 - t) * (mx - x0) + 2 * t * (x1 - mx), 2 * (1 - t) * (my - y0) + 2 * t * (y1 - my)
            tl = math.hypot(tx, ty)
            hw = (w0 + (w1 - w0) * t ** .8) / 2 * (.72 if j == 0 else 1)
            side_a.append((qx - ty / tl * hw, qy + tx / tl * hw))
            side_b.append((qx + ty / tl * hw, qy - tx / tl * hw))
        rays += f'<path d="{_smooth(side_a + side_b[::-1], closed=True)}" fill="{ink}" stroke-width="2"/>'
    face = (f'<path d="M{cx - 96} {cy - 28}Q{cx - 66} {cy + 8} {cx - 36} {cy - 24}" stroke-width="10.5"/>'
            f'<path d="M{cx - 84} {cy - 15}Q{cx - 66} {cy - 3} {cx - 48} {cy - 13}" stroke-width="9"/>'
            f'<path d="M{cx + 38} {cy - 25}Q{cx + 70} {cy + 9} {cx + 97} {cy - 30}" stroke-width="10.5"/>'
            f'<path d="M{cx + 51} {cy - 13}Q{cx + 70} {cy - 2} {cx + 86} {cy - 16}" stroke-width="9"/>'
            f'<path d="M{cx - 44} {cy + 52}Q{cx + 2} {cy + 96} {cx + 46} {cy + 48}" stroke-width="10.5"/>'
            f'<path d="M{cx - 26} {cy + 67}Q{cx + 2} {cy + 84} {cx + 28} {cy + 64}" stroke-width="9"/>')
    inked = (f'<g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round" filter="url(#aInk)">'
             f'{circle}{rays}{face}</g>')

    # Splatter flicked off the brush.
    spl = ""
    for x, y, rr, col in [(232, 236, 9, "#4f8fbf"), (262, 204, 5, "#4f8fbf"), (806, 262, 7, "#f0a02b"), (838, 300, 4, "#f0a02b"),
                          (214, 800, 6, "#f0a02b"), (792, 828, 8, "#4f8fbf"), (826, 790, 4, "#4f8fbf"), (186, 276, 4, "#f0a02b")]:
        spl += f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{col}" fill-opacity=".8"/>'
    spl = f'<g filter="url(#aDab)">{spl}</g>'

    grain = ('<rect x="90" y="90" width="844" height="844" filter="url(#aGrainD)"/>'
             '<rect x="90" y="90" width="844" height="844" filter="url(#aGrainL)"/>')
    return doc(defs, paper, sky + sun + cheeks + spl + inked + grain, rim_top=0, rim_bottom=0, rim_dark=.05)


# ---------------------------------------------------------------- 50: two-colour risograph

def _dots(x0, y0, x1, y1, pitch, angle, cover):
    """Halftone: dots on a rotated grid; cover(x, y) gives ink coverage 0..1 and sets each dot's size."""
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    half = math.hypot(x1 - x0, y1 - y0) / 2
    k = int(half / pitch) + 1
    d = []
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            x, y = mx + (i * ca - j * sa) * pitch, my + (i * sa + j * ca) * pitch
            if not (x0 <= x <= x1 and y0 <= y <= y1):
                continue
            c = cover(x, y)
            if c <= .02:
                continue
            rr = pitch * min(.74, math.sqrt(c / math.pi))
            d.append(f"M{x - rr:.1f} {y:.1f}a{rr:.1f} {rr:.1f} 0 1 0 {2 * rr:.1f} 0a{rr:.1f} {rr:.1f} 0 1 0 {-2 * rr:.1f} 0Z")
    return "".join(d)


def b():
    """A checklist card printed in two spot inks, fluorescent pink and blue, a little out of register."""
    pink, blue, over, paper_c = "#ff4f9e", "#2b50d8", "#2c1a86", "#f3eee2"
    rot = "rotate(-6 500 520)"
    X0, X1, Y0, Y1, R = 262, 738, 214, 826, 62          # the card, before it is tilted
    rows = [(336, 606), (520, 690), (704, 646)]         # row centre y, right end of its bar
    dx, dr = 360, 60                                    # disc centre x, radius
    card = f"M{X0 + R} {Y0}H{X1 - R}a{R} {R} 0 0 1 {R} {R}V{Y1 - R}a{R} {R} 0 0 1 {-R} {R}H{X0 + R}a{R} {R} 0 0 1 {-R} {-R}V{Y0 + R}a{R} {R} 0 0 1 {R} {-R}Z"
    holes = ""
    for y, xe in rows:
        holes += f"M{dx - dr} {y}a{dr} {dr} 0 1 0 {2 * dr} 0a{dr} {dr} 0 1 0 {-2 * dr} 0Z"
        holes += f"M{460 + 23} {y - 23}H{xe - 23}a23 23 0 0 1 0 46H{460 + 23}a23 23 0 0 1 0 -46Z"
    tick = "M{0} {1}l22 24l44 -52"

    sun_c, sun_r = (738, 266), 144
    shadow_dots = _dots(240, 200, 860, 900, 15, 28, lambda x, y: .2 + .42 * max(0, min(1, (y - 250) / 560)))
    sun_dots = _dots(540, 60, 960, 470, 15, 28,
                     lambda x, y: (lambda q: .62 * (1 - q) ** 1.3 if 0 <= q < 1 else 0)((math.hypot(x - sun_c[0], y - sun_c[1]) - sun_r) / 120))

    def pink_layer(c):
        discs = "".join(f'<circle cx="{dx}" cy="{y}" r="{dr + 1}"/>' for y, _ in rows[:2])
        discs += f'<circle cx="{dx}" cy="{rows[2][0]}" r="{dr - 9}" fill="none" stroke="{c}" stroke-width="20"/>'
        return (f'<g fill="{c}"><circle cx="{sun_c[0]}" cy="{sun_c[1]}" r="{sun_r}"/><path d="{sun_dots}"/>'
                f'<g clip-path="url(#bShadowClip)"><g mask="url(#bNotCard)"><path d="{shadow_dots}"/></g></g>'
                f'<g transform="{rot}">{discs}</g></g>')

    def blue_layer(c):
        ticks = "".join(f'<path d="{tick.format(dx - 30, y + 2)}"/>' for y, _ in rows[:2])
        return (f'<g transform="translate(6 5)"><g transform="{rot}"><path d="{card}{holes}" fill="{c}" fill-rule="evenodd"/>'
                f'<g fill="none" stroke="{c}" stroke-width="21" stroke-linecap="round" stroke-linejoin="round">{ticks}</g></g></g>')

    def speckle(fid, seed, k, b0):
        return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="90" y="90" width="844" height="844" color-interpolation-filters="sRGB">'
                f'<feTurbulence type="fractalNoise" baseFrequency="1.15" numOctaves="2" seed="{seed}" result="n"/>'
                f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {k} {b0}" result="s"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="{seed + 3}" result="m"/>'
                f'<feColorMatrix in="m" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -.55 1.22" result="mm"/>'
                f'<feComposite in="SourceGraphic" in2="s" operator="in" result="a"/>'
                f'<feComposite in="a" in2="mm" operator="in"/></filter>')

    defs = f"""
{speckle("bInkP", 5, 10, -2.75)}
{speckle("bInkB", 12, 10, -2.65)}
{_grain("bGrainD", .9, 4, (.2, .18, .16), .3, -.125)}
{_grain("bGrainL", .7, 8, (1, 1, .98), .36, -.16)}
<clipPath id="bShadowClip"><path d="{card}" transform="translate(40 44) {rot}"/></clipPath>
<mask id="bNotCard"><rect width="1024" height="1024" fill="#fff"/><path d="{card}" transform="{rot}" fill="#000"/></mask>
<mask id="bPinkMask"><g filter="url(#bInkP)">{pink_layer("#fff")}</g></mask>
"""
    background = f'<rect width="1024" height="1024" fill="{paper_c}"/>'
    art = (f'<g filter="url(#bInkP)">{pink_layer(pink)}</g>'
           f'<g filter="url(#bInkB)">{blue_layer(blue)}</g>'
           f'<g mask="url(#bPinkMask)"><g filter="url(#bInkB)">{blue_layer(over)}</g></g>'
           '<rect x="90" y="90" width="844" height="844" filter="url(#bGrainD)"/>'
           '<rect x="90" y="90" width="844" height="844" filter="url(#bGrainL)"/>')
    return doc(defs, background, art, rim_top=0, rim_bottom=0, rim_dark=.05)


# ---------------------------------------------------------------- 51: synthwave chrome

def _glint(x, y, r, opacity=1):
    k = r * .035
    star = (f"M{x} {y - r}Q{x + k} {y - k} {x + r} {y}Q{x + k} {y + k} {x} {y + r}"
            f"Q{x - k} {y + k} {x - r} {y}Q{x - k} {y - k} {x} {y - r}Z")
    s = r * .42
    k2 = s * .1
    diag = (f"M{x - s} {y - s}Q{x} {y - k2} {x + s} {y - s}Q{x + k2} {y} {x + s} {y + s}"
            f"Q{x} {y + k2} {x - s} {y + s}Q{x - k2} {y} {x - s} {y - s}Z")
    return (f'<g opacity="{opacity}"><circle cx="{x}" cy="{y}" r="{r * .62}" fill="url(#cGlintG)"/>'
            f'<path d="{star}" fill="#fff"/><path d="{diag}" fill="#fff" opacity=".85"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .1}" fill="#fff"/></g>')


def c():
    """A mirror-chrome check mark in front of a banded sunset sun, over a neon grid."""
    rng = random.Random(3)
    H = 622
    sx, sy, sr = 512, 404, 246
    P = [(283, 500), (448, 668), (772, 312)]
    def grown(g):
        """The check's outline pushed out by g on every side."""
        (ax, ay), (bx, by), (qx, qy) = P
        la, lb = math.hypot(ax - bx, ay - by), math.hypot(qx - bx, qy - by)
        ends = [(ax + (ax - bx) / la * g, ay + (ay - by) / la * g), P[1], (qx + (qx - bx) / lb * g, qy + (qy - by) / lb * g)]
        return _poly(_stroke_poly(ends, 108 + 2 * g))
    face, bevel, edge = grown(0), grown(15), grown(25)
    y0, y1 = 258, 770
    defs = f"""
{lin("cSky", [(0, "#0d0530"), (.3, "#2a0b63"), (.56, "#7a1796"), (.76, "#e0318f"), (.9, "#ff6a6a"), (1, "#ffb04a")], y1=100, y2=H, user=True)}
{lin("cFloor", [(0, "#4a0f6e"), (.12, "#220743"), (1, "#05010d")], y1=H, y2=924, user=True)}
{lin("cSun", [(0, "#fff987"), (.38, "#ffc44d"), (.68, "#ff5f7e"), (1, "#e720b4")], y1=sy - sr, y2=sy + sr, user=True)}
{lin("cFace", [(0, "#0a1470"), (.16, "#2a5cf0"), (.34, "#7fdcff"), (.47, "#f4feff"), (.5, "#ffffff"), (.505, "#2a0a5c"),
               (.6, "#8b1fa6"), (.76, "#ff4fa8"), (.9, "#ffb65e"), (1, "#fff4a8")], y1=y0, y2=y1, user=True)}
{lin("cBevel", [(0, "#f6feff"), (.22, "#8fd0ff"), (.44, "#1d1a86"), (.52, "#0e0638"), (.7, "#a02a96"), (.86, "#ff86c8"), (1, "#5b0f66")], y1=y0, y2=y1, user=True)}
{lin("cRidge", [(0, "#1a0850", .95), (1, "#5b1890", 0)], y1=505, y2=585, user=True)}
{lin("cGridFade", [(0, "#fff", 0), (.1, "#fff", .55), (1, "#fff", 1)], y1=H, y2=924, user=True)}
{rad("cGlintG", [(0, "#fff", .95), (.3, "#bff3ff", .55), (1, "#6fd8ff", 0)])}
{rad("cSunGlow", [(0, "#ff7ad9", .75), (.6, "#ff3fa0", .28), (1, "#ff3fa0", 0)])}
{blur("cB6", 6)}{blur("cB26", 26)}{blur("cB3", 3)}
<clipPath id="cFaceClip"><path d="{face}"/></clipPath>
<clipPath id="cSkyClip"><rect x="0" y="0" width="1024" height="{H}"/></clipPath>
<mask id="cGridMask"><rect x="0" y="{H}" width="1024" height="{1024 - H}" fill="url(#cGridFade)"/></mask>
{_grain("cGrain", .9, 6, (1, 1, 1), .5, -.24)}
"""
    # Sun with horizontal slots cut from its lower half.
    bands, y, hgt, gap = "", sy - 34, 6, 38
    while y < sy + sr:
        bands += f'<rect x="{sx - sr - 4}" y="{y:.0f}" width="{2 * sr + 8}" height="{hgt:.0f}" fill="#000"/>'
        y += hgt + gap
        hgt, gap = hgt + 4, max(13, gap - 5)
    defs += f'<mask id="cSunMask"><rect width="1024" height="1024" fill="#fff"/>{bands}</mask>'
    stars = ""
    for _ in range(46):
        x, yy = rng.uniform(110, 914), rng.uniform(108, 400)
        if math.hypot(x - sx, yy - sy) < sr + 26:
            continue
        stars += f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{rng.choice([1.6, 2, 2.4, 3.2]):.1f}" fill="#fff" opacity="{rng.uniform(.45, .95):.2f}"/>'
    sky = (f'<rect width="1024" height="1024" fill="url(#cSky)"/>{stars}'
           f'<circle cx="{sx}" cy="{sy}" r="{sr * 1.7}" fill="url(#cSunGlow)"/>'
           f'<g clip-path="url(#cSkyClip)"><circle cx="{sx}" cy="{sy}" r="{sr}" fill="url(#cSun)" mask="url(#cSunMask)"/></g>')
    # Floor grid.
    lines = ""
    for k in range(-16, 17):
        lines += f'<line x1="{512 + k * 14}" y1="{H}" x2="{512 + k * 150}" y2="940"/>'
    for i in range(1, 10):
        yy = H + 318 * (i / 9) ** 2.1
        lines += f'<line x1="90" y1="{yy:.1f}" x2="934" y2="{yy:.1f}"/>'
    floor = (f'<rect x="0" y="{H}" width="1024" height="{1024 - H}" fill="url(#cFloor)"/>'
             f'<g mask="url(#cGridMask)"><g stroke="#ff3fd4" stroke-width="8" opacity=".75" filter="url(#cB6)">{lines}</g>'
             f'<g stroke="#ff8df0" stroke-width="3">{lines}</g></g>'
             f'<rect x="0" y="{H - 14}" width="1024" height="28" fill="#5fe9ff" opacity=".75" filter="url(#cB6)"/>'
             f'<rect x="0" y="{H - 2}" width="1024" height="4" fill="#eaffff"/>')
    # Chrome check: dark edge, bevel, mirror face with a jagged horizon reflected in it.
    ridge = "M180 600L180 528L236 512L286 530L338 506L392 524L440 500L498 522L548 508L602 528L654 504L706 522L760 506L812 526L860 512L860 600Z"
    check = (f'<path d="{edge}" fill="#ff2fd0" opacity=".85" filter="url(#cB26)" stroke="#ff2fd0" stroke-width="20" stroke-linejoin="round"/>'
             f'<path d="{edge}" fill="#3ff0ff" opacity=".5" filter="url(#cB6)" transform="translate(0 -4)"/>'
             f'<path d="{edge}" fill="#12052f" stroke="#12052f" stroke-width="6" stroke-linejoin="miter"/>'
             f'<path d="{bevel}" fill="url(#cBevel)"/>'
             f'<path d="{face}" fill="url(#cFace)"/>'
             f'<g clip-path="url(#cFaceClip)"><path d="{ridge}" fill="url(#cRidge)"/>'
             f'<rect x="560" y="352" width="300" height="9" fill="#fff" opacity=".42"/><rect x="560" y="372" width="300" height="4" fill="#fff" opacity=".3"/>'
             f'<rect x="520" y="424" width="320" height="6" fill="#fff" opacity=".5"/>'
             f'<rect x="200" y="640" width="600" height="7" fill="#fff0a0" opacity=".4"/><rect x="200" y="658" width="600" height="3" fill="#fff0a0" opacity=".3"/>'
             f'<path d="{face}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="5" transform="translate(2.5 3.5)"/>'
             f'<path d="{face}" fill="none" stroke="#1a0646" stroke-opacity=".5" stroke-width="5" transform="translate(-2.5 -3.5)"/></g>')
    glints = _glint(800, 262, 84) + _glint(252, 470, 44, .95) + _glint(470, 640, 26, .8)
    grain = '<rect x="90" y="90" width="844" height="844" filter="url(#cGrain)" opacity=".2"/>'
    return doc(defs, sky + floor, check + glints + grain, rim_top=.45, rim_bottom=.12)


# ---------------------------------------------------------------- 52: blueprint

def _arrow(x, y, ang, s=15, spread=20):
    """An open arrowhead whose tip is at (x, y) and which points along ang (degrees)."""
    out = ""
    for sgn in (-1, 1):
        t = math.radians(ang + 180 + sgn * spread)
        out += f"M{x:.1f} {y:.1f}l{s * math.cos(t):.1f} {s * math.sin(t):.1f}"
    return out


def d():
    """The checkbox as an engineering drawing: centre lines, dimensions, a radius callout and a title block."""
    bg, white, cyan = "#17479c", "#f6fbff", "#a6dcff"
    cx, cy, S, R = 488, 488, 200, 84
    font = 'font-family="SF Mono, Menlo, Courier New, monospace"'
    step = 824 / 32
    minor = "".join(f"M{100 + i * step:.2f} 90V934M90 {100 + i * step:.2f}H934" for i in range(33) if i % 4)
    major = "".join(f"M{100 + i * step:.2f} 90V934M90 {100 + i * step:.2f}H934" for i in range(0, 33, 4))
    defs = f"""
{rad("dGlow", [(0, "#3f7fe0", .55), (1, "#3f7fe0", 0)], cx=.5, cy=.45, r=.62)}
<pattern id="dHatch" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
<line x1="-1" y1="6.5" x2="14" y2="6.5" stroke="{cyan}" stroke-width="2.2"/></pattern>
{_grain("dGrain", .75, 5, (1, 1, 1), .5, -.22)}
{_grain("dBlotch", .012, 8, (.03, .1, .32), 1.2, -.5, octaves=3)}
"""
    background = (f'<rect width="1024" height="1024" fill="{bg}"/><rect width="1024" height="1024" fill="url(#dGlow)"/>'
                  '<rect x="90" y="90" width="844" height="844" filter="url(#dBlotch)" opacity=".55"/>'
                  f'<path d="{minor}" stroke="{cyan}" stroke-opacity=".13" stroke-width="1.6" fill="none"/>'
                  f'<path d="{major}" stroke="{cyan}" stroke-opacity=".3" stroke-width="2.2" fill="none"/>')

    def rrect(inset):
        x0, y0, x1, y1, r = cx - S + inset, cy - S + inset, cx + S - inset, cy + S - inset, R - inset
        return (f"M{x0 + r} {y0}H{x1 - r}a{r} {r} 0 0 1 {r} {r}V{y1 - r}a{r} {r} 0 0 1 {-r} {r}"
                f"H{x0 + r}a{r} {r} 0 0 1 {-r} {-r}V{y0 + r}a{r} {r} 0 0 1 {r} {-r}Z")
    thin = f'fill="none" stroke="{cyan}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    thin2 = thin.replace('stroke-width="3"', 'stroke-width="2.4"')
    thick = f'fill="none" stroke="{white}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"'

    # Centre lines (long dash, dot) through the box, and small crosses at the corner-radius centres.
    cl = (f'<path d="M{cx - S - 62} {cy}H{cx + S + 62}M{cx} {cy - S - 66}V{cy + S + 40}" {thin} stroke-dasharray="34 9 5 9"/>')
    crosses = "".join(f"M{x - 11} {y}h22M{x} {y - 11}v22" for x in (cx - S + R, cx + S - R) for y in (cy - S + R, cy + S - R))
    cl += f'<path d="{crosses}" {thin2}/>'

    box = f'<path d="{rrect(0)}" {thick}/><path d="{rrect(30)}" {thin}/>'

    # The tick: two arms at a true right angle, drawn as an outline with faint hatching.
    u = (.656, -.755)
    p1 = (cx - 22, cy + 94)
    p2 = (p1[0] + u[0] * 400, p1[1] + u[1] * 400)
    p0 = (p1[0] + u[1] * 128, p1[1] - u[0] * 128)
    w = 66
    tick_pts = _stroke_poly([p0, p1, p2], w)
    tick_d = _poly(tick_pts)
    tick = (f'<path d="{tick_d}" fill="{bg}" stroke="{bg}" stroke-width="14" stroke-linejoin="round"/>'
            f'<path d="{tick_d}" fill="url(#dHatch)" opacity=".5"/>'
            f'<path d="{tick_d}" {thick}/>'
            f'<path d="M{p0[0]:.1f} {p0[1]:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}" {thin2} stroke-dasharray="20 7 4 7"/>')

    # Dimensions.
    yd, xd = cy + S + 74, cx - S - 80
    dims = (f"M{cx - S} {cy + S + 16}V{yd + 14}M{cx + S} {cy + S + 16}V{yd + 14}"
            f"M{cx - S} {yd}H{cx - 44}M{cx + 44} {yd}H{cx + S}" + _arrow(cx - S, yd, 180) + _arrow(cx + S, yd, 0)
            + f"M{cx - S - 16} {cy - S}H{xd - 14}M{cx - S - 16} {cy + S}H{xd - 14}"
            f"M{xd} {cy - S}V{cy - 44}M{xd} {cy + 44}V{cy + S}" + _arrow(xd, cy - S, -90) + _arrow(xd, cy + S, 90))
    # Radius callout on the top-left corner.
    ax, ay = cx - S + R - R * .7071, cy - S + R - R * .7071
    dims += f"M{ax:.1f} {ay:.1f}L{ax - 62:.1f} {ay - 62:.1f}H{ax - 150:.1f}" + _arrow(ax, ay, 45)
    # Right angle at the tick's inner corner.
    bis = (u[1] + u[0], -u[0] + u[1])
    bl = math.hypot(*bis)
    vx, vy = p1[0] + bis[0] / bl * w / 2 * math.sqrt(2), p1[1] + bis[1] / bl * w / 2 * math.sqrt(2)
    ar = 66
    dims += (f"M{vx + u[1] * ar:.1f} {vy - u[0] * ar:.1f}A{ar} {ar} 0 0 1 {vx + u[0] * ar:.1f} {vy + u[1] * ar:.1f}")
    # Thickness of the tick, taken off its tip.
    n = (-u[1], u[0])
    c1 = (p2[0] + n[0] * w / 2, p2[1] + n[1] * w / 2)
    c2 = (p2[0] - n[0] * w / 2, p2[1] - n[1] * w / 2)
    for q in (c1, c2):
        dims += f"M{q[0] + u[0] * 12:.1f} {q[1] + u[1] * 12:.1f}L{q[0] + u[0] * 58:.1f} {q[1] + u[1] * 58:.1f}"
    e1 = (c1[0] + u[0] * 44, c1[1] + u[1] * 44)
    e2 = (c2[0] + u[0] * 44, c2[1] + u[1] * 44)
    ang = math.degrees(math.atan2(n[1], n[0]))
    dims += f"M{e1[0]:.1f} {e1[1]:.1f}L{e2[0]:.1f} {e2[1]:.1f}" + _arrow(*e1, ang) + _arrow(*e2, ang + 180)
    dim = f'<path d="{dims}" {thin}/>'

    def label(x, y, s, size=25, anchor="middle", rot=None, weight=500, spacing=1, fill=cyan):
        tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
        return (f'<text x="{x:.1f}" y="{y:.1f}" {font} font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" '
                f'text-anchor="{anchor}" fill="{fill}"{tr}>{s}</text>')
    text = (label(cx, yd + 9, "400") + label(xd + 9, cy, "400", rot=-90)
            + label(ax - 148, ay - 72, "R84", anchor="start")
            + label(vx - 30, vy - ar - 10, "90°", size=23)
            + label(e2[0] + 12, e2[1] - 14, "66", anchor="start")
            + label(152, 178, "DET. A  TODAY", size=17, anchor="start", spacing=2.5)
            + label(152, 202, "ALL DIMS IN PT", size=13, anchor="start", spacing=2.5))

    # Title block in the bottom-right corner.
    tx0, ty0, tx1, ty1 = 592, 800, 848, 868
    tb = (f'<rect x="{tx0}" y="{ty0}" width="{tx1 - tx0}" height="{ty1 - ty0}" fill="{bg}" stroke="{white}" stroke-width="4"/>'
          f'<path d="M{tx0} {ty0 + 38}H{tx1}M{tx0 + 128} {ty0 + 38}V{ty1}M{tx0 + 190} {ty0 + 38}V{ty1}" {thin2}/>'
          + label(tx0 + 14, ty0 + 27, "SUPERROUTINE", size=21, anchor="start", weight=700, spacing=3.2, fill=white)
          + label(tx0 + 12, ty1 - 10, "DAILY CHECK", size=13.5, anchor="start", spacing=1.6)
          + label(tx0 + 159, ty1 - 10, "1:1", size=13.5, spacing=1.2)
          + label(tx0 + 223, ty1 - 10, "A-52", size=13.5, spacing=1.2))
    grain = '<rect x="90" y="90" width="844" height="844" filter="url(#dGrain)" opacity=".16"/>'
    return doc(defs, background, cl + box + tick + dim + text + tb + grain, rim_top=0, rim_bottom=0, rim_dark=.12)


START = 49
VARIANTS = [("Ink and watercolour", a), ("Two-colour risograph", b), ("Synthwave chrome", c), ("Blueprint", d)]
