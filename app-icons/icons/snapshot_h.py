"""snapshot: style round, set h."""
import math  # noqa: F401
import random
from lib import T, blur, lin, rad, doc  # noqa: F401

APP = "snapshot"


# ---------------------------------------------------------------- shared drawing helpers

def _smooth(pts, closed=False):
    """Catmull-Rom spline through pts as a cubic Bezier path."""
    n = len(pts)

    def P(i):
        return pts[i % n] if closed else pts[max(0, min(n - 1, i))]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        d += (f"C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} "
              f"{p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return d + ("Z" if closed else "")


def _hand(pts, seed, amp=3.0, step=40, closed=False):
    """A hand-drawn line through pts: resampled, jittered, smoothed."""
    rnd = random.Random(seed)
    out, n = [], len(pts)
    for i in range(n if closed else n - 1):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        k = max(1, round(math.hypot(x1 - x0, y1 - y0) / step))
        out += [(x0 + (x1 - x0) * j / k, y0 + (y1 - y0) * j / k) for j in range(k)]
    if not closed:
        out.append(pts[-1])
    return _smooth([(x + rnd.uniform(-amp, amp), y + rnd.uniform(-amp, amp)) for x, y in out], closed)


def _blob(cx, cy, rx, ry, seed, wob=.14, n=13):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + rnd.uniform(-wob, wob)
        pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
    return _smooth(pts, True)


def _disc(x, y, r):
    return f"M{x - r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2 * r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2 * r:.1f} 0Z"


def _specks(seed, n, r0, r1, box=(100, 100, 924, 924)):
    """Random tiny discs as one path: grain that still averages out cleanly at 64 px."""
    rnd = random.Random(seed)
    return "".join(_disc(rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]), rnd.uniform(r0, r1)) for _ in range(n))


def _pol(cx, cy, r, deg):
    t = math.radians(deg)
    return cx + r * math.cos(t), cy + r * math.sin(t)


# ---------------------------------------------------------------- 44: ink and watercolour

def _wash(fid, seed, scale=34, rim=.75):
    """Watercolour: ragged displaced edge, blotchy pigment, darker pooled rim."""
    return f"""<filter id="{fid}" x="-25%" y="-25%" width="150%" height="150%">
<feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="{seed}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feGaussianBlur in="d" stdDeviation="1.6" result="s"/>
<feTurbulence type="fractalNoise" baseFrequency="0.016" numOctaves="4" seed="{seed + 5}" result="n2"/>
<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.5 0 0 0 .1" result="m"/>
<feComposite in="s" in2="m" operator="in" result="body"/>
<feMorphology in="s" operator="erode" radius="6" result="er"/>
<feGaussianBlur in="er" stdDeviation="5" result="erb"/>
<feComposite in="s" in2="erb" operator="out" result="edge"/>
<feColorMatrix in="edge" type="matrix" values=".7 0 0 0 0  0 .7 0 0 0  0 0 .7 0 0  0 0 0 {rim} 0" result="edged"/>
<feMerge><feMergeNode in="body"/><feMergeNode in="edged"/></feMerge>
</filter>"""


def a():
    """A sunset landscape in loose washes, caught inside a hand-inked selection marquee."""
    INK = "#2b2521"
    x0, y0, x1, y1 = 238, 300, 786, 712
    defs = "".join([
        _wash("wSky", 3, 44, .5), _wash("wSun", 9, 16, .8), _wash("wFar", 14, 30), _wash("wNear", 21, 36, .9),
        _wash("wDrop", 30, 6, .9),
        """<filter id="ink" x="-6%" y="-6%" width="112%" height="112%">
<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="4" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>
""",
        rad("vig", [(0, "#fff8e6", .5), (.6, "#f6ecd4", 0), (1, "#b79a63", .32)], r=.72),
    ])
    bg = ('<rect width="1024" height="1024" fill="#f5ecd6"/><rect width="1024" height="1024" fill="url(#vig)"/>')

    # ---- washes (multiply so overlaps deepen like real pigment)
    sky = _smooth([(206, 318), (300, 262), (430, 286), (560, 250), (700, 272), (822, 300), (806, 420),
                   (826, 520), (700, 566), (520, 548), (360, 580), (214, 548), (228, 430)], True)
    far = _smooth([(190, 610), (286, 540), (372, 468), (452, 528), (540, 578), (640, 520), (720, 492),
                   (826, 560), (806, 640), (742, 700), (520, 720), (204, 706)], True)
    near = _smooth([(186, 672), (300, 628), (420, 610), (540, 654), (660, 622), (730, 596), (772, 622),
                    (748, 690), (690, 772), (500, 760), (330, 782), (196, 752)], True)
    rnd = random.Random(8)
    drops = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [
        (176, 786, 9, "#1c7f86"), (150, 742, 4, "#1c7f86"), (236, 812, 5, "#1c7f86"), (858, 258, 8, "#f0593a"),
        (880, 300, 4, "#f0593a"), (822, 226, 5, "#f2a93b"), (868, 668, 6, "#6f74c9"), (890, 706, 3.5, "#6f74c9"),
        (160, 330, 5, "#f2a93b"), (188, 286, 3, "#f0593a")])
    washes = f"""
<g style="mix-blend-mode:multiply">
<g filter="url(#wSky)" opacity=".8"><path d="{sky}" fill="#f8c77a"/></g>
<g filter="url(#wSky)" opacity=".5"><path d="{_blob(330, 350, 150, 70, 2)}" fill="#f49a73"/></g>
<g filter="url(#wSun)" opacity=".92"><path d="{_blob(602, 430, 92, 90, 5, .05)}" fill="#f0553a"/></g>
<g filter="url(#wFar)" opacity=".8"><path d="{far}" fill="#7d83d6"/></g>
<g filter="url(#wNear)" opacity=".85"><path d="{near}" fill="#2a9a90"/></g>
<g filter="url(#wDrop)" opacity=".8">{drops}</g>
</g>"""

    # ---- ink: every dash of the marquee is its own little stroke
    def stroke(d, w=10, op=1):
        return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

    dashes, k = [], 0
    for (ax, ay), (bx, by) in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        L = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / L, (by - ay) / L
        n = round((L - 60) / 76)
        pitch = (L - 60) / n
        for i in range(n):
            s = 46 + i * pitch
            e = s + pitch * .56 + rnd.uniform(-5, 5)
            j1, j2 = rnd.uniform(-3.5, 3.5), rnd.uniform(-3.5, 3.5)
            p, q = (ax + ux * s - uy * j1, ay + uy * s + ux * j1), (ax + ux * e - uy * j2, ay + uy * e + ux * j2)
            k += 1
            dashes.append(stroke(_hand([p, q], 100 + k, 1.2, 24), 10.5 + rnd.uniform(-1.2, 1.2)))
    handles = ""
    for i, (hx, hy) in enumerate([(x0, y0), (x1, y0), (x0, y1)]):
        s = 21
        sq = _hand([(hx - s, hy - s), (hx + s, hy - s + 2), (hx + s - 1, hy + s), (hx - s + 2, hy + s - 1)], 40 + i, 2.2, 30, True)
        handles += f'<path d="{sq}" fill="#fbf5e6" stroke="{INK}" stroke-width="9.5" stroke-linejoin="round"/>'
    # crosshair cursor dragging the last corner
    cx, cy = x1 + 4, y1 + 6
    cross = (stroke(_hand([(cx - 70, cy - 2), (cx - 20, cy)], 61, 1.6, 26), 11) + stroke(_hand([(cx + 20, cy + 1), (cx + 72, cy - 1)], 62, 1.6, 26), 11)
             + stroke(_hand([(cx + 1, cy - 70), (cx, cy - 20)], 63, 1.6, 26), 11) + stroke(_hand([(cx - 1, cy + 20), (cx + 2, cy + 70)], 64, 1.6, 26), 11)
             + f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="{INK}"/>')
    # loose contour drawing, deliberately not registered with the washes
    sun_pts = [_pol(612, 424, 90 + (3 if i % 2 else -2), 14 + i * 360 / 12) for i in range(13)]
    sun_pts.append(_pol(612, 424, 84, 40))
    lines = (
        stroke(_smooth(sun_pts), 8)
        + stroke(_hand([(246, 590), (300, 540), (366, 474), (392, 470), (450, 520), (536, 578)], 71, 3, 44), 8)
        + stroke(_hand([(522, 584), (600, 536), (660, 506), (716, 500), (780, 548)], 72, 3, 44), 8)
        + stroke(_hand([(246, 664), (330, 626), (420, 614), (520, 646), (560, 652), (660, 624), (760, 590), (780, 590)], 73, 3, 46), 8)
        + stroke(_hand([(262, 584), (318, 530), (372, 482), (398, 480)], 75, 4, 40), 3.5, .8)
        + stroke(_hand([(560, 566), (640, 520), (700, 502)], 76, 4, 40), 3.5, .8)
        + "".join(stroke(_hand([(x, y), (x + 16, y + 34)], 80 + i, 1.5, 20), 6, .9)
                  for i, (x, y) in enumerate([(300, 664), (332, 656), (366, 650), (640, 656), (674, 648), (708, 640)]))
        + stroke(_smooth([(306, 392), (326, 376), (344, 390), (364, 372), (386, 384)]), 7)
        + stroke(_smooth([(410, 340), (424, 328), (438, 338), (452, 326), (468, 334)]), 6)
    )
    art = f"""{washes}
<g filter="url(#ink)">{''.join(dashes)}{lines}{handles}{cross}</g>
<path d="{_specks(31, 2600, .8, 2.1)}" fill="#7a5a2c" opacity=".2"/><path d="{_specks(33, 500, 1.4, 3)}" fill="#7a5a2c" opacity=".16"/>
<path d="{_specks(32, 1500, .8, 2.2)}" fill="#fffaf0" opacity=".4"/>"""
    return doc(defs, bg, art, rim_top=0, rim_bottom=0, rim_dark=.1)


# ---------------------------------------------------------------- 45: two-colour risograph

def _half(x0, y0, x1, y1, pitch, deg, cov):
    """Halftone dots on a rotated screen; cov(x, y) -> 0..1 ink coverage."""
    t = math.radians(deg)
    c, s = math.cos(t), math.sin(t)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    n = int((math.hypot(x1 - x0, y1 - y0) / 2 + pitch) / pitch) + 1
    out = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = cx + (i * c - j * s) * pitch, cy + (i * s + j * c) * pitch
            if x0 - pitch < x < x1 + pitch and y0 - pitch < y < y1 + pitch:
                k = max(0, min(1, cov(x, y)))
                r = pitch * (math.sqrt(k / math.pi) if k < .7 else .472 + (k - .7) * .83)   # merges to solid at 1
                if r > .9:
                    out.append(_disc(x, y, r))
    return "".join(out)


def _riso_defs(n, seed):
    """Ink that never lays down perfectly: pin-holes (a mask of specks) plus slow density drift."""
    return f"""<mask id="pin{n}"><rect width="1024" height="1024" fill="#fff"/><path d="{_specks(seed, 2600, .7, 1.8)}" fill="#000"/>
<path d="{_specks(seed + 1, 70, 2, 3.6)}" fill="#000" fill-opacity=".8"/></mask>
<filter id="drift{n}" filterUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">
<feTurbulence type="fractalNoise" baseFrequency="0.009" numOctaves="2" seed="{seed}" result="n2"/>
<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 .58" result="m2"/>
<feComposite in="SourceGraphic" in2="m2" operator="in"/></filter>"""


def b():
    """A window, the region dragged out of it and the cursor: orange and blue ink, overprinted."""
    O, B = "#ff6730", "#3560c4"
    wx0, wy0, wx1, wy1 = 152, 196, 606, 566          # the window (blue)
    sx0, sy0, sx1, sy1 = 372, 396, 756, 716          # the selection (orange)
    bar = 80
    cur = "M0 0V104L27 79L46 122L66 113L47 72H82Z"
    ctf = f'transform="translate({sx1 - 26} {sy1 - 22}) scale(1.42)"'
    defs = "".join([
        _riso_defs("O", 3), _riso_defs("B", 17),
        f'<clipPath id="cBody"><path clip-rule="evenodd" d="M0 0H1024V1024H0ZM{sx0} {sy0}H{sx1}V{sy1}H{sx0}Z"/></clipPath>',
        f'<clipPath id="cSel"><rect x="{sx0}" y="{sy0}" width="{sx1 - sx0}" height="{sy1 - sy0}"/></clipPath>',
        f'<clipPath id="cWin"><rect x="{wx0}" y="{wy0}" width="{wx1 - wx0}" height="{wy1 - wy0}" rx="34"/></clipPath>',
        f'<mask id="mBar"><rect width="1024" height="1024" fill="#fff"/>'
        + "".join(f'<circle cx="{wx0 + 50 + i * 46}" cy="{wy0 + bar / 2}" r="15" fill="#000"/>' for i in range(3)) + '</mask>',
    ])
    bg = ('<rect width="1024" height="1024" fill="#f3eee2"/>'
          f'<path d="{_specks(40, 1500, .8, 2.1)}" fill="#6b5a3e" opacity=".18"/>'
          f'<path d="{_specks(41, 700, .8, 2)}" fill="#fff" opacity=".7"/>')

    def reg(x, y, col):
        return (f'<g fill="none" stroke="{col}" stroke-width="3.5"><circle cx="{x}" cy="{y}" r="15"/>'
                f'<path d="M{x - 27} {y}H{x + 27}M{x} {y - 27}V{y + 27}"/></g>')

    sky = _half(sx0, sy0, sx1, sy1, 19, 18, lambda x, y: .1 + .8 * max(0, (y - sy0) / (sy1 - sy0)) ** 1.6)
    orange = f"""
<g clip-path="url(#cSel)"><path d="{sky}" fill="{O}"/></g>
<circle cx="{sx0 + 300}" cy="{sy0 + 104}" r="54" fill="{O}"/>
<rect x="{sx0}" y="{sy0}" width="{sx1 - sx0}" height="{sy1 - sy0}" fill="none" stroke="{O}" stroke-width="17"/>
{''.join(f'<rect x="{x - 25}" y="{y - 25}" width="50" height="50" fill="{O}"/>' for x, y in [(sx0, sy0), (sx1, sy0), (sx0, sy1)])}
{''.join(f'<circle cx="{wx0 + 50 + i * 46}" cy="{wy0 + bar / 2}" r="15" fill="{O}"/>' for i in range(3))}
<path d="{cur}" {ctf} fill="{O}" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>
{reg(806, 236, O)}
<rect x="196" y="800" width="40" height="40" fill="{O}"/>"""
    body = _half(wx0, wy0 + bar, wx1, wy1, 17, 45, lambda x, y: .1 + .34 * ((wx1 - x) / (wx1 - wx0) + (y - wy0) / (wy1 - wy0)) / 2)
    hills = f"M{sx0} {sy1}V{sy1 - 96}L{sx0 + 104} {sy1 - 196}L{sx0 + 196} {sy1 - 104}L{sx0 + 236} {sy1 - 140}L{sx1} {sy1 - 20}V{sy1}Z"
    blue = f"""
<g clip-path="url(#cWin)"><g clip-path="url(#cBody)"><path d="{body}" fill="{B}"/></g>
<rect x="{wx0}" y="{wy0}" width="{wx1 - wx0}" height="{bar}" fill="{B}" mask="url(#mBar)"/></g>
<rect x="{wx0}" y="{wy0}" width="{wx1 - wx0}" height="{wy1 - wy0}" rx="34" fill="none" stroke="{B}" stroke-width="16"/>
<path d="M{wx0 + 44} {wy0 + bar + 48}h170M{wx0 + 44} {wy0 + bar + 92}h112" stroke="{B}" stroke-width="20" fill="none"/>
<g clip-path="url(#cSel)"><path d="{hills}" fill="{B}"/></g>
<path d="{cur}" {ctf} fill="none" stroke="{B}" stroke-width="11" stroke-linejoin="round"/>
{reg(806, 236, B)}
<rect x="212" y="816" width="40" height="40" fill="{B}"/>"""
    art = f"""<g mask="url(#pinO)"><g filter="url(#driftO)">{orange}</g></g>
<g style="mix-blend-mode:multiply" mask="url(#pinB)"><g filter="url(#driftB)" transform="translate(9 -7) rotate(.7 512 512)">{blue}</g></g>"""
    return doc(defs, bg, art, rim_top=0, rim_bottom=0, rim_dark=.08)


# ---------------------------------------------------------------- 46: synthwave chrome

def _glint(x, y, L, w=5, op=1):
    star = f"M0 {-L}L{w} {-w}L{L} 0L{w} {w}L0 {L}L{-w} {w}L{-L} 0L{-w} {-w}Z"
    return (f'<g transform="translate({x} {y})" opacity="{op}"><circle r="{L * .5}" fill="url(#glintG)"/>'
            f'<path d="{star}" fill="#fff"/><path d="{star}" fill="#fff" transform="rotate(45) scale(.42)"/></g>')


def c():
    """A mirror-chrome lens orb in chrome viewfinder corners, over the neon grid at sunset."""
    HZ = 632                                           # horizon
    cx, cy, R = 512, 500, 146                           # the orb
    rnd = random.Random(12)
    chrome = [(0, "#0a0b4a"), (.2, "#2a49d8"), (.4, "#8fdcff"), (.5, "#ffffff"), (.515, "#1d0638"), (.62, "#7a1890"),
              (.78, "#ff4f6e"), (.9, "#ffb04a"), (1, "#fff2ad")]
    defs = "".join([
        lin("sky", [(0, "#0a0428"), (.3, "#2a0a5c"), (.62, "#7a1483"), (.86, "#e8436c"), (1, "#ffb14e")], 0, 100, 0, HZ, user=True),
        lin("floor", [(0, "#3a0d6b"), (.25, "#190640"), (1, "#05020f")], 0, HZ, 0, 924, user=True),
        lin("sun", [(0, "#fff36b"), (.45, "#ffb23e"), (.8, "#ff4a6e"), (1, "#e02a8e")]),
        lin("chH", chrome), lin("chV", chrome, 0, 0, 1, 0), lin("chVr", chrome, 1, 0, 0, 0),
        lin("chRing", [(0, "#fff8d6"), (.22, "#ffb04a"), (.42, "#b3246f"), (.5, "#22063f"), (.53, "#f4fdff"), (.75, "#5aa7ff"), (1, "#0d0f58")]),
        lin("orb", [(0, "#080838"), (.22, "#2440cf"), (.42, "#83d7ff"), (.53, "#ffffff"), (.54, "#1b0534"), (.66, "#8a1c93"),
                    (.82, "#ff4f6e"), (.93, "#ffb04a"), (1, "#fff2ad")]),
        rad("orbRim", [(0, "#000", 0), (.72, "#000", 0), (1, "#07021c", .7)]),
        rad("glintG", [(0, "#fff", .95), (.25, "#bff4ff", .45), (1, "#7fe9ff", 0)]),
        rad("haze", [(0, "#ffd27a", .9), (.5, "#ff5a8a", .35), (1, "#ff5a8a", 0)]),
        f'<clipPath id="orbC"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>',
        f'<clipPath id="floorC"><rect x="0" y="{HZ}" width="1024" height="400"/></clipPath>',
        f'<mask id="sunM"><rect width="1024" height="1024" fill="#fff"/>'
        + "".join(f'<rect x="150" y="{400 + i * 34 - (4 + i * 2.4) / 2:.1f}" width="724" height="{4 + i * 2.4:.1f}" fill="#000"/>' for i in range(8))
        + '</mask>',
        blur("g6", 6), blur("g14", 14), blur("g30", 30),
    ])
    stars = "".join(f'<circle cx="{rnd.uniform(110, 914):.0f}" cy="{rnd.uniform(110, 380):.0f}" r="{rnd.choice([1.6, 2, 2.6, 3.4]):.1f}" fill="#fff" opacity="{rnd.uniform(.4, 1):.2f}"/>'
                    for _ in range(46))
    # perspective floor
    hl = "".join(f"M90 {HZ + 292 * (i / 9) ** 2.1:.1f}H934" for i in range(1, 10))
    vl = "".join(f"M{512 + k * 26} {HZ}L{512 + k * 150} 930" for k in range(-9, 10))
    grid = (f'<g clip-path="url(#floorC)"><path d="{hl}{vl}" stroke="#ff2fd0" stroke-width="9" fill="none" opacity=".55" filter="url(#g6)"/>'
            f'<path d="{hl}{vl}" stroke="#ff7bea" stroke-width="3.2" fill="none"/></g>')
    bg = f"""<rect width="1024" height="{HZ}" fill="url(#sky)"/>{stars}
<ellipse cx="512" cy="{HZ}" rx="520" ry="150" fill="url(#haze)" opacity=".7"/>
<circle cx="512" cy="430" r="268" fill="#ff5a8a" opacity=".55" filter="url(#g30)"/>
<circle cx="512" cy="430" r="250" fill="url(#sun)" mask="url(#sunM)"/>
<rect y="{HZ}" width="1024" height="400" fill="url(#floor)"/>{grid}
<rect x="0" y="{HZ - 3}" width="1024" height="6" fill="#fff5c9"/>
<rect x="0" y="{HZ - 10}" width="1024" height="20" fill="#ff9ae8" opacity=".8" filter="url(#g6)"/>"""

    # chrome frame corners: two mitred bars each, bands running along the bar
    q0, q1, arm, t = 188, 836, 168, 54

    def corner(sx, sy):
        ox, oy = (q0 if sx > 0 else q1), (q0 if sy > 0 else q1)

        def P(pts):
            return " ".join(f"{ox + sx * x},{oy + sy * y}" for x, y in pts)
        h = P([(0, 0), (arm, 0), (arm - 14, t), (t, t)])
        v = P([(0, 0), (t, t), (t, arm - 14), (0, arm)])
        hi_h = P([(10, 7), (arm - 12, 7)]) if sy > 0 else P([(t + 4, t - 7), (arm - 22, t - 7)])
        hi_v = P([(7, 12), (7, arm - 12)]) if sx > 0 else P([(t - 7, t + 6), (t - 7, arm - 22)])
        return (f'<polygon points="{h}" fill="url(#chH)"/><polygon points="{v}" fill="url(#{"chV" if sx > 0 else "chVr"})"/>'
                f'<polyline points="{hi_h}" stroke="#fff" stroke-width="3.5" stroke-opacity=".85" fill="none" stroke-linecap="round"/>'
                f'<polyline points="{hi_v}" stroke="#fff" stroke-width="3.5" stroke-opacity=".7" fill="none" stroke-linecap="round"/>'
                f'<polygon points="{h}" fill="none" stroke="#12052e" stroke-width="4" stroke-linejoin="round"/>'
                f'<polygon points="{v}" fill="none" stroke="#12052e" stroke-width="4" stroke-linejoin="round"/>'), h, v
    cs = [corner(sx, sy) for sx, sy in [(1, 1), (-1, 1), (1, -1), (-1, -1)]]
    glow = "".join(f'<polygon points="{h}"/><polygon points="{v}"/>' for _, h, v in cs)
    corners = (f'<g fill="#28e8ff" stroke="#28e8ff" stroke-width="16" opacity=".75" filter="url(#g14)">{glow}</g>'
               + "".join(x for x, _, _ in cs))

    # the orb: sky above a bowed horizon, grid below, in a chrome bezel
    RO = R + 46
    refl = "".join(f'<path d="M{cx - R} {cy + 8 + i * i * 7.5:.0f}Q{cx} {cy + 44 + i * i * 13:.0f} {cx + R} {cy + 8 + i * i * 7.5:.0f}" stroke="#ffd0f4" stroke-width="{2 + i * .7:.1f}" fill="none" opacity=".75"/>'
                   for i in range(1, 5))
    refl += "".join(f'<path d="M{cx + k * 9} {cy + 26}Q{cx + k * 30} {cy + 80} {cx + k * 74} {cy + R}" stroke="#ffd0f4" stroke-width="2.4" fill="none" opacity=".6"/>'
                    for k in range(-5, 6))
    orb = f"""
<circle cx="{cx}" cy="{cy + 10}" r="{RO + 16}" fill="#ff2fd0" opacity=".6" filter="url(#g30)"/>
<circle cx="{cx}" cy="{cy}" r="{RO + 4}" fill="#12052e"/>
<circle cx="{cx}" cy="{cy}" r="{RO}" fill="url(#chRing)"/>
<circle cx="{cx}" cy="{cy}" r="{RO - 7}" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{R + 15}" fill="url(#chH)"/>
<circle cx="{cx}" cy="{cy}" r="{R + 7}" fill="#12052e"/>
<g clip-path="url(#orbC)">
<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#orb)"/>
<path d="M{cx - R - 4} {cy + 2}Q{cx} {cy + 40} {cx + R + 4} {cy + 2}V{cy + R + 4}H{cx - R - 4}Z" fill="url(#orbLow)"/>
{refl}
<ellipse cx="{cx}" cy="{cy + 16}" rx="62" ry="15" fill="#fff6c4" filter="url(#g6)"/>
<path d="M{cx - 96} {cy - 62}Q{cx - 40} {cy - 122} {cx + 36} {cy - 112}" stroke="#fff" stroke-width="10" stroke-linecap="round" fill="none" opacity=".7" filter="url(#g6)"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#orbRim)"/>
</g>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#bff4ff" stroke-opacity=".6" stroke-width="2.5"/>"""
    defs += lin("orbLow", [(0, "#1b0534"), (.2, "#5d1387"), (.55, "#ff4f6e"), (.85, "#ffb04a"), (1, "#fff2ad")])
    glints = _glint(cx - 82, cy - 88, 96, 6) + _glint(q0 + 6, q0 + 8, 74, 5) + _glint(q1 - arm + 30, q1 - 6, 50, 4, .9) + _glint(cx + RO * .72, cy - RO * .68, 46, 3.5, .9)
    spatter = (f'<path d="{_specks(60, 2600, .7, 1.7)}" fill="#fff" opacity=".1"/>'
               f'<path d="{_specks(61, 2600, .7, 1.7)}" fill="#0a0220" opacity=".13"/>')
    return doc(defs, bg, corners + orb + glints + spatter, rim_top=.5, rim_bottom=.1)


# ---------------------------------------------------------------- 47: blueprint

def d():
    """Front elevation of a camera as an engineering drawing: centre lines, dimensions, title block."""
    W, C = "#f3fbff", "#a6e0ff"
    bx0, by0, bx1, by1 = 252, 372, 772, 702            # body
    lx, ly, lr = 512, 548, 142                         # lens
    font = 'font-family="Menlo, Monaco, Courier New, monospace" font-weight="700"'
    defs = "".join([
        rad("bpV", [(0, "#2a66c4"), (.6, "#1d4fa4"), (1, "#143a80")], r=.75),
        '<pattern id="hatch" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<line x1="0" y1="0" x2="0" y2="13" stroke="{C}" stroke-width="2.6" stroke-opacity=".55"/></pattern>',
        """<filter id="bpN" x="0" y="0" width="1" height="1">
<feTurbulence type="fractalNoise" baseFrequency="0.008" numOctaves="3" seed="6"/>
<feColorMatrix type="matrix" values="0 0 0 0 .75  0 0 0 0 .9  0 0 0 0 1  0 0 0 1.6 -.72"/></filter>""",
    ])
    step = 824 / 32
    minor = "".join(f"M{100 + i * step:.2f} 100V924M100 {100 + i * step:.2f}H924" for i in range(1, 32) if i % 4)
    major = "".join(f"M{100 + i * step:.2f} 100V924M100 {100 + i * step:.2f}H924" for i in range(4, 32, 4))
    bg = f"""<rect width="1024" height="1024" fill="#1d4fa4"/><rect x="100" y="100" width="824" height="824" fill="url(#bpV)"/>
<rect x="100" y="100" width="824" height="824" filter="url(#bpN)" opacity=".16"/>
<path d="{minor}" stroke="#bfe6ff" stroke-opacity=".13" stroke-width="1.6" fill="none"/>
<path d="{major}" stroke="#bfe6ff" stroke-opacity=".28" stroke-width="2.2" fill="none"/>"""

    def line(dd, w, col=W, extra=""):
        return f'<path d="{dd}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

    def arrow(x, y, deg, s=20):
        return f'<path d="M0 0L{-s} {-s * .3}L{-s} {s * .3}Z" fill="{C}" transform="translate({x} {y}) rotate({deg})"/>'

    def text(x, y, s, size=26, anchor="middle", extra="", col=W):
        return f'<text x="{x}" y="{y}" {font} font-size="{size}" fill="{col}" text-anchor="{anchor}" letter-spacing="1.5" {extra}>{s}</text>'

    dx = math.sqrt(lr ** 2 - (ly - 432) ** 2)
    knurl = "".join(f"M{_pol(lx, ly, lr - 15, t)[0]:.1f} {_pol(lx, ly, lr - 15, t)[1]:.1f}L{_pol(lx, ly, lr - 2, t)[0]:.1f} {_pol(lx, ly, lr - 2, t)[1]:.1f}"
                    for t in range(0, 360, 6))
    hexa = " ".join(f"{_pol(lx, ly, 34, 30 + 60 * i)[0]:.1f},{_pol(lx, ly, 34, 30 + 60 * i)[1]:.1f}" for i in range(6))
    blades = "".join(f"M{_pol(lx, ly, 34, 30 + 60 * i)[0]:.1f} {_pol(lx, ly, 34, 30 + 60 * i)[1]:.1f}L{_pol(lx, ly, 62, 75 + 60 * i)[0]:.1f} {_pol(lx, ly, 62, 75 + 60 * i)[1]:.1f}"
                     for i in range(6))
    camera = (
        # faint section hatching
        f'<path d="{_disc(lx, ly, 108)}{_disc(lx, ly, 84)}" fill="url(#hatch)" fill-rule="evenodd"/>'
        f'<rect x="{bx0}" y="452" width="62" height="{by1 - 452}" fill="url(#hatch)" opacity=".8"/>'
        f'<path d="M418 {by0}L442 320H582L606 {by0}Z" fill="url(#hatch)" opacity=".8"/>'
        # body
        + f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" rx="36" fill="none" stroke="{W}" stroke-width="12"/>'
        + line(f"M418 {by0}L442 320H582L606 {by0}", 12)
        + line(f"M292 {by0}V350H366V{by0}M304 350V{by0}M316 350V{by0}M328 350V{by0}M342 350V{by0}M354 350V{by0}", 5.5)
        + line(f"M668 {by0}V346H726V{by0}", 8)
        + line(f"M{bx0} 432H{lx - dx:.1f}M{lx + dx:.1f} 432H{bx1}", 4.5)
        + line(f"M{bx0 + 62} 452V{by1}", 4.5)
        + f'<rect x="286" y="390" width="78" height="28" rx="5" fill="none" stroke="{W}" stroke-width="4.5"/>'
        + f'<circle cx="716" cy="403" r="13" fill="none" stroke="{W}" stroke-width="4.5"/>'
        # lens
        + f'<circle cx="{lx}" cy="{ly}" r="{lr}" fill="none" stroke="{W}" stroke-width="12"/>'
        + f'<circle cx="{lx}" cy="{ly}" r="{lr - 16}" fill="none" stroke="{W}" stroke-width="3.5"/>'
        + line(knurl, 2.6)
        + f'<circle cx="{lx}" cy="{ly}" r="108" fill="none" stroke="{W}" stroke-width="8"/>'
        + f'<circle cx="{lx}" cy="{ly}" r="84" fill="none" stroke="{W}" stroke-width="3.5"/>'
        + f'<circle cx="{lx}" cy="{ly}" r="62" fill="none" stroke="{W}" stroke-width="8"/>'
        + f'<polygon points="{hexa}" fill="none" stroke="{W}" stroke-width="4"/>' + line(blades, 3)
    )
    dash = 'stroke-dasharray="34 9 5 9"'
    centre = (line(f"M{lx} 286V738", 3, C, dash) + line(f"M214 {ly}H800", 3, C, dash)
              + line("M716 380V426M693 403H739", 2.4, C))
    # dimensions
    px, py = _pol(lx, ly, lr, -52)
    dims = (
        line(f"M{bx0} 718V796M{bx1} 718V796M{bx0} 780H{bx1}", 3, C) + arrow(bx0, 780, 180) + arrow(bx1, 780, 0)
        + text(lx, 771, "520", 30)
        + line(f"M788 {by0}H866M788 {by1}H866M850 {by0}V{by1}", 3, C) + arrow(850, by0, -90) + arrow(850, by1, 90)
        + text(840, ly, "330", 30, extra=f'transform="rotate(-90 840 {ly})"')
        + line(f"M{px:.1f} {py:.1f}L654 292H792", 3, C) + arrow(px, py, 180 - math.degrees(math.atan2(292 - py, px - 654)) + 180)
        + text(724, 280, "&#216;284", 30)
    )
    # title block
    tx0, ty0, tx1, ty1 = 566, 818, 822, 884
    block = (
        f'<rect x="{tx0}" y="{ty0}" width="{tx1 - tx0}" height="{ty1 - ty0}" fill="none" stroke="{W}" stroke-width="3.5"/>'
        + line(f"M{tx0 + 150} {ty0}V{ty1}M{tx0 + 150} {ty0 + 33}H{tx1}", 2.4)
        + text(tx0 + 75, ty0 + 30, "SNAPSHOT", 21) + text(tx0 + 75, ty0 + 54, "FRONT ELEV.", 15, col=C)
        + text(tx0 + 203, ty0 + 24, "DWG 047", 15, col=C) + text(tx0 + 203, ty0 + 56, "1:1", 17)
    )
    notes = text(190, 252, "A", 34, "start") + line("M184 264H226", 3, C) + text(238, 250, "CAPTURE UNIT", 17, "start", col=C)
    sheet = (f'<path d="{T}" transform="translate(512 512) scale(.925) translate(-512 -512)" fill="none" stroke="{C}" '
             f'stroke-opacity=".55" stroke-width="3"/>')
    art = f"""{sheet}{camera}{centre}{dims}{block}{notes}
<path d="{_specks(50, 1400, .8, 2)}" fill="#dff3ff" opacity=".16"/>"""
    return doc(defs, bg, art, rim_top=0, rim_bottom=0, rim_dark=.15)


START = 44
VARIANTS = [("Ink and watercolour", a), ("Two-colour risograph", b), ("Synthwave chrome", c), ("Blueprint", d)]
