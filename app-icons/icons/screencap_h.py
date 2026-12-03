"""screencap: style round, set h (ink and watercolour, risograph, synthwave chrome, blueprint)."""
import math  # noqa: F401
import random
from lib import T, blur, lin, rad, doc  # noqa: F401

APP = "screencap"

FULL = 'filterUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024" color-interpolation-filters="sRGB"'
ARROW = [(0, 0), (0, 84), (20, 66), (35, 100), (50, 93.5), (35.5, 60), (62, 60)]  # pointer, 100 units tall


def _rr(x, y, w, h, r):
    return (f"M{x + r} {y}H{x + w - r}Q{x + w} {y} {x + w} {y + r}V{y + h - r}Q{x + w} {y + h} {x + w - r} {y + h}"
            f"H{x + r}Q{x} {y + h} {x} {y + h - r}V{y + r}Q{x} {y} {x + r} {y}Z")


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


def _poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def _place(pts, x, y, s, rot=0):
    c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(x + s * (px * c - py * n), y + s * (px * n + py * c)) for px, py in pts]


def _offset(pts, d):
    """Polygon grown outward by d (mitred corners)."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sign = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy)
        nx, ny = dy / ln * sign, -dx / ln * sign
        lines.append(((x1 + nx * d, y1 + ny * d), (dx, dy), (nx, ny)))
    out = []
    for i in range(n):
        (p, r, _), (q, s, _) = lines[i - 1], lines[i]
        cross = r[0] * s[1] - r[1] * s[0]
        t = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / cross
        out.append((p[0] + t * r[0], p[1] + t * r[1]))
    return out, [ln[2] for ln in lines]


def _mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def _ramp(cols, t):
    t = max(0, min(1, t)) * (len(cols) - 1)
    i = min(int(t), len(cols) - 2)
    return _mix(cols[i], cols[i + 1], t - i)


# ---------------------------------------------------------------------------------------------------------
# 1. Ink and watercolour
# ---------------------------------------------------------------------------------------------------------

def _wash_filter(fid, box, seed, scale=40, freq=.011, edge=1.0, base=.6):
    x, y, w, h = box
    return f"""<filter id="{fid}" filterUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d0"/>
<feGaussianBlur in="d0" stdDeviation="1.4" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency=".017" numOctaves="2" seed="{seed + 7}" result="b"/>
<feColorMatrix in="b" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.8 0 0 0 -.85" result="ba"/>
<feComposite in="d" in2="ba" operator="in" result="blot"/>
<feComponentTransfer in="d" result="base"><feFuncA type="linear" slope="{base}"/></feComponentTransfer>
<feGaussianBlur in="d" stdDeviation="7" result="db"/>
<feComposite in="d" in2="db" operator="out" result="edge0"/>
<feComponentTransfer in="edge0" result="edge"><feFuncA type="linear" slope="{1.7 * edge}"/></feComponentTransfer>
<feMerge><feMergeNode in="base"/><feMergeNode in="blot"/><feMergeNode in="edge"/></feMerge>
</filter>"""


def _ink_filter(fid, seed, scale, box=(0, 0, 1024, 1024)):
    x, y, w, h = box
    return f"""<filter id="{fid}" filterUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="{seed}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency=".2" numOctaves="1" seed="{seed + 2}" result="n2"/>
<feDisplacementMap in="d" in2="n2" scale="5" xChannelSelector="G" yChannelSelector="R"/>
</filter>"""


def a():
    """A little monitor sketched in ink, loose washes, and a pointer clicking a red record blot."""
    ink = "#2a2321"
    wdefs = []

    def wash(body, box, seed, op=1.0, scale=30, freq=.014, edge=1.0, base=.6):
        fid = f"w{len(wdefs)}"
        wdefs.append(_wash_filter(fid, box, seed, scale, freq, edge, base))
        return f'<g style="mix-blend-mode:multiply" opacity="{op}"><g filter="url(#{fid})">{body}</g></g>'

    def line(d, w=9, extra=""):
        return (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" '
                f'stroke-linejoin="round" {extra}/>')

    # Geometry
    ox, oy, ow, oh = 192, 222, 640, 420       # monitor outer
    ix, iy, iw, ih = 226, 256, 572, 352       # screen
    dcx, dcy, dr = 448, 390, 88               # record blot
    cur = _place(ARROW, 496, 402, 2.06, -3)

    # Hand-drawn outlines: each runs a little past its start instead of closing neatly.
    outer = (f"M{ox + 30} {oy + 4}C{ox + 200} {oy - 6} {ox + ow - 180} {oy + 6} {ox + ow - 30} {oy}"
             f"Q{ox + ow + 4} {oy} {ox + ow} {oy + 40}C{ox + ow + 8} {oy + 150} {ox + ow - 6} {oy + oh - 160} {ox + ow + 2} {oy + oh - 34}"
             f"Q{ox + ow} {oy + oh + 2} {ox + ow - 40} {oy + oh}C{ox + ow - 220} {oy + oh + 8} {ox + 200} {oy + oh - 6} {ox + 34} {oy + oh + 2}"
             f"Q{ox - 4} {oy + oh} {ox} {oy + oh - 40}C{ox - 8} {oy + oh - 150} {ox + 8} {oy + 150} {ox - 2} {oy + 34}"
             f"Q{ox} {oy - 2} {ox + 44} {oy + 2}L{ox + 92} {oy - 3}")
    inner = (f"M{ix + 8} {iy}C{ix + 200} {iy + 6} {ix + iw - 200} {iy - 5} {ix + iw} {iy + 3}"
             f"C{ix + iw + 6} {iy + 120} {ix + iw - 5} {iy + ih - 120} {ix + iw + 2} {iy + ih}"
             f"C{ix + iw - 200} {iy + ih - 6} {ix + 200} {iy + ih + 6} {ix - 2} {iy + ih - 2}"
             f"C{ix + 6} {iy + ih - 120} {ix - 5} {iy + 120} {ix + 3} {iy - 12}")
    neck = "M458 644C456 684 450 716 440 744M566 642C568 684 574 716 586 746"
    base = "M352 760C400 742 620 740 676 758C688 772 676 786 656 786C560 792 440 790 372 788C346 786 340 772 352 760"
    # Loose spiral round the blot.
    pts = []
    for k in range(0, 41):
        t = math.radians(-120 + k * 10.2)
        r = dr + 9 + 5 * math.sin(k * .55) + k * .12
        pts.append((dcx + 7 + r * math.cos(t), dcy - 7 + r * .97 * math.sin(t)))
    ring = "M" + " ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    cur_d = _rpoly(cur, 9)
    ticks = "M632 338L668 306M656 378L704 364M594 318L604 278"
    hatch = "M470 668L500 652M468 692L520 664M470 716L540 678M492 730L556 696M528 734L566 714M400 772L430 760M440 776L480 760"

    bg = ('<rect width="1024" height="1024" fill="#f6eed9"/>'
          '<rect width="1024" height="1024" filter="url(#mottle)" opacity=".45"/>')

    art = "".join([
        # loose warm wash thrown behind the whole thing
        wash('<path d="M300 150C520 96 800 150 880 330C930 470 880 600 760 690C820 760 700 850 560 830'
             'C380 850 200 800 170 660C110 520 150 250 300 150Z" fill="#f5b532"/>', (90, 90, 850, 800), 57, .46, 60, .008, .8, .42),
        # ground shadow
        wash('<ellipse cx="530" cy="800" rx="250" ry="24" fill="#4d5a9c"/>', (240, 750, 590, 100), 40, .5, 20, .02),
        # stand
        wash('<path d="M452 640L572 646L592 748L690 770L668 796L356 792L340 764L436 746Z" fill="#7f7ba6"/>',
             (310, 610, 420, 220), 44, .62, 22, .02),
        # the paper of the monitor: opaque gouache so the warm wash does not show through the bezel
        f'<path d="{_rr(ox + 5, oy + 5, ow - 10, oh - 10, 30)}" fill="#f9f3e3"/>',
        wash(f'<path d="{_rr(ox + 10, oy + 320, ow - 6, oh - 316, 30)}" fill="#a9a3c0"/>', (170, 520, 690, 150), 48, .36, 22, .02),
        # screen: blue wash that slips out under the frame, wet violet and teal dropped in
        '<g mask="url(#halo)">'
        + wash(f'<path d="M{ix - 4} {iy + 18}L{ix + iw - 26} {iy + 2}L{ix + iw + 10} {iy + ih - 14}L{ix + iw - 50} {iy + ih + 30}'
               f'L{ix + 250} {iy + ih + 8}L{ix + 60} {iy + ih + 40}L{ix - 62} {iy + ih + 66}L{ix - 26} {iy + ih - 60}Z" fill="#1c8ecb"/>',
               (130, 200, 760, 520), 3, .84, 46, .010, 1.0, .55)
        + wash(f'<path d="M{ix + 20} {iy + 190}C{ix + 120} {iy + 150} {ix + 240} {iy + 250} {ix + 400} {iy + 228}L{ix + 430} {iy + ih - 4}H{ix + 10}Z" fill="#1c8ecb"/>',
               (190, 400, 520, 240), 35, .3, 34, .012, 1.3, .35)
        + wash(f'<g filter="url(#soft2)"><path d="M{ix + 280} {iy}H{ix + iw}V{iy + 250}C{ix + 440} {iy + 220} {ix + 350} {iy + 120} {ix + 280} {iy}Z" fill="#4337ad"/></g>',
               (420, 200, 440, 400), 21, .66, 30, .014, .5)
        + wash(f'<g filter="url(#soft2)"><ellipse cx="{ix + 120}" cy="{iy + ih - 40}" rx="160" ry="60" fill="#1fb5a0"/></g>',
               (150, 440, 420, 260), 25, .55, 30, .014, .5)
        + '</g>',
        # record blot, two layers of red
        wash(f'<ellipse cx="{dcx}" cy="{dcy}" rx="{dr}" ry="{dr - 3}" fill="#ea3e28"/>', (dcx - 140, dcy - 140, 280, 280), 22, .96, 26),
        wash(f'<g filter="url(#soft)"><ellipse cx="{dcx + 14}" cy="{dcy + 24}" rx="{dr - 30}" ry="{dr - 38}" fill="#b3122a"/></g>',
             (dcx - 140, dcy - 140, 280, 280), 31, .55, 20, .02, .3),
        # splatter
        wash('<circle cx="250" cy="170" r="13" fill="#ea3e28"/><circle cx="286" cy="196" r="6" fill="#ea3e28"/>'
             '<circle cx="214" cy="212" r="4" fill="#ea3e28"/>', (180, 130, 140, 120), 61, .9, 20, .03),
        wash('<circle cx="806" cy="742" r="12" fill="#1c8ecb"/><circle cx="772" cy="776" r="5" fill="#1c8ecb"/>'
             '<circle cx="838" cy="706" r="5" fill="#1c8ecb"/>', (740, 680, 130, 130), 63, .9, 20, .03),
        # pointer: opaque white gouache, grey wash down its right side
        f'<g filter="url(#inkC)"><path d="{cur_d}" fill="#fcf8ee"/></g>',
        wash(f'<path d="{_poly([cur[3], cur[4], cur[5], cur[6], (cur[6][0] - 34, cur[6][1] - 6), (cur[5][0] - 18, cur[5][1] + 10)])}" fill="#8a84b4"/>',
             (480, 400, 230, 260), 71, .5, 14, .02),
        # ink, drawn twice so the line looks gone-over
        f'<g filter="url(#inkA)">{line(outer, 10)}{line(inner, 7)}{line(neck, 8)}{line(base, 9)}{line(ring, 6)}'
        f'{line(cur_d, 9)}{line(ticks, 7)}{line(hatch, 3.5)}</g>',
        f'<g filter="url(#inkB)" opacity=".7">{line(outer, 4)}{line(inner, 3.5)}{line(base, 4)}{line(cur_d, 3.5)}</g>',
        # paper tooth over everything
        '<rect width="1024" height="1024" filter="url(#paper)" style="mix-blend-mode:multiply"/>',
    ])
    defs = "".join(wdefs + [
        _ink_filter("inkA", 4, 15), _ink_filter("inkB", 13, 24), _ink_filter("inkC", 4, 15, (440, 370, 260, 300)),
        f"""<filter id="paper" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".3" numOctaves="2" seed="9" result="t"/>
<feDiffuseLighting in="t" surfaceScale="1.0" diffuseConstant="1.13" lighting-color="#fffaf0"><feDistantLight azimuth="225" elevation="62"/></feDiffuseLighting>
</filter>
<filter id="mottle" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".006" numOctaves="2" seed="12"/>
<feColorMatrix type="matrix" values="0 0 0 0 .78  0 0 0 0 .62  0 0 0 0 .36  1.6 0 0 0 -.62"/>
</filter>
<mask id="halo" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">
<rect width="1024" height="1024" fill="#fff"/><ellipse cx="{dcx + 6}" cy="{dcy - 4}" rx="{dr + 27}" ry="{dr + 24}" fill="#000"/>
<path d="{_rpoly(_offset(cur, 5)[0], 10)}" fill="#000"/></mask>""",
        blur("soft", 16), blur("soft2", 30),
    ])
    return doc(defs, bg, art, rim_top=0, rim_bottom=0, rim_dark=.1)


# ---------------------------------------------------------------------------------------------------------
# 2. Two-colour risograph
# ---------------------------------------------------------------------------------------------------------

def _halftone(box, pitch, fn, angle=45, cx=512, cy=512):
    x0, y0, x1, y1 = box
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    n = int(1500 / pitch)
    out = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = cx + (i * c - j * s) * pitch, cy + (i * s + j * c) * pitch
            if x0 - pitch <= x <= x1 + pitch and y0 - pitch <= y <= y1 + pitch:
                r = fn(x, y)
                if r > .5:
                    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
    return "".join(out)


def b():
    """Clapperboard in blue over a fluorescent-orange sun; the pointer is knocked out of the slate."""
    blue, orange = "#1d4fd8", "#ff5b2e"
    cx, cy, R = 418, 396, 246

    # --- orange plate: the halftone sun, the sticks, the pointer
    def sun_r(x, y):
        d = ((x - cx) * .62 + (y - cy) * .78) / R       # -1 lit corner .. 1 shaded corner
        return 19 * (.33 + .47 * max(0, min(1, (d + 1.0) / 1.25)))
    sun = f'<g mask="url(#sunM)"><g clip-path="url(#sunC)">{_halftone((cx - R, cy - R, cx + R, cy + R), 19, sun_r, 45, cx, cy)}</g></g>'

    # --- blue plate: slate, stripes, halftone shadow.  Local frame: sticks on top, slate below.
    sw, bar, gap, sh = 528, 74, 10, 262
    board = 'transform="translate(236 470) rotate(-6)"'
    arm = f'transform="rotate(-19 6 -2) translate(0 {-bar - 4})"'
    bar_d = _rr(0, 0, sw, bar, 12)
    slate_d = _rr(0, bar + gap, sw, sh, 22)

    def stripes(lean):
        out, x = [], -70
        while x < sw + 80:
            out.append(f"M{x} {bar}L{x + lean} 0H{x + lean + 48}L{x + 48} {bar}Z")
            x += 96
        return "".join(out)

    cur = _place(ARROW, 196, bar + gap + 30, 2.02, 0)
    cur_d = _rpoly(cur, 9)

    defs = "".join([
        f'<clipPath id="sunC"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>',
        f'<clipPath id="barC"><path d="{bar_d}"/></clipPath>',
        f'<mask id="slateM" maskUnits="userSpaceOnUse" x="-50" y="-50" width="700" height="500">'
        f'<rect x="-50" y="-50" width="700" height="500" fill="#fff"/><path d="{cur_d}" fill="#000"/></mask>',
        # a paper keyline keeps the sticks legible where they cross the sun
        f'<mask id="sunM" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024"><rect width="1024" height="1024" fill="#fff"/>'
        f'<g {board} fill="#000" stroke="#000" stroke-width="22" stroke-linejoin="round"><path d="{bar_d}"/><g {arm}><path d="{bar_d}"/></g></g></mask>',
        # the shadow is the slate pushed down-right, minus the slate itself
        f'<mask id="shM" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">'
        f'<g {board}><path d="{slate_d}" transform="translate(40 34)" fill="#fff"/><path d="{slate_d}" fill="#000" stroke="#000" stroke-width="6"/></g></mask>',
        # ink that did not take evenly: soft mottle + slow density drift
        f"""<filter id="inkBlue" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="4" result="t"/>
<feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.2 0 0 0 -.12" result="sp"/>
<feTurbulence type="fractalNoise" baseFrequency=".02 .006" numOctaves="2" seed="8" result="t2"/>
<feColorMatrix in="t2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .5 0 0 0 .73" result="dr"/>
<feComposite in="SourceGraphic" in2="sp" operator="in" result="a"/><feComposite in="a" in2="dr" operator="in"/>
</filter>
<filter id="inkOrange" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="17" result="t"/>
<feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.2 0 0 0 -.1" result="sp"/>
<feTurbulence type="fractalNoise" baseFrequency=".006 .02" numOctaves="2" seed="23" result="t2"/>
<feColorMatrix in="t2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .5 0 0 0 .74" result="dr"/>
<feComposite in="SourceGraphic" in2="sp" operator="in" result="a"/><feComposite in="a" in2="dr" operator="in"/>
</filter>
<filter id="rpaper" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2" seed="2"/>
<feColorMatrix type="matrix" values="0 0 0 0 .42  0 0 0 0 .36  0 0 0 0 .26  3 0 0 0 -1.72"/>
</filter>""",
    ])
    bg = ('<rect width="1024" height="1024" fill="#f3eddf"/>'
          '<rect width="1024" height="1024" filter="url(#rpaper)" opacity=".26"/>')

    reg = '<circle cx="806" cy="208" r="13"/><path d="M784 208H828M806 186V230"/>'
    orange_plate = (
        f'<g fill="{orange}">{sun}'
        f'<g {board}><path d="{bar_d}"/><path d="{cur_d}"/><g {arm}><path d="{bar_d}"/></g></g>'
        f'<g fill="none" stroke="{orange}" stroke-width="3">{reg}</g></g>')
    blue_plate = (
        f'<g fill="{blue}">'
        f'<g mask="url(#shM)">{_halftone((230, 480, 860, 900), 17, lambda x, y: 4.7, 45, 500, 700)}</g>'
        f'<g {board}><g mask="url(#slateM)"><path d="{slate_d}"/></g>'
        f'<g clip-path="url(#barC)"><path d="{stripes(36)}"/></g>'
        f'<g {arm}><g clip-path="url(#barC)"><path d="{stripes(-36)}"/></g></g></g>'
        f'<g fill="none" stroke="{blue}" stroke-width="3">{reg}</g></g>')
    art = (f'<g transform="translate(14 26)">'
           f'<g style="mix-blend-mode:multiply" opacity=".94" transform="translate(9 -7) rotate(.6 512 512)"><g filter="url(#inkOrange)">{orange_plate}</g></g>'
           f'<g style="mix-blend-mode:multiply" opacity=".9"><g filter="url(#inkBlue)">{blue_plate}</g></g>'
           f'</g>')
    return doc(defs, bg, art, rim_top=0, rim_bottom=0, rim_dark=.08)


# ---------------------------------------------------------------------------------------------------------
# 3. Synthwave chrome
# ---------------------------------------------------------------------------------------------------------

def _glint(x, y, r, rot=0, op=1):
    k = r * .06
    star = (f"M0 {-r}Q{k} {-k} {r} 0Q{k} {k} 0 {r}Q{-k} {k} {-r} 0Q{-k} {-k} 0 {-r}Z")
    return (f'<g transform="translate({x} {y}) rotate({rot})" opacity="{op}">'
            f'<circle r="{r * .42}" fill="#fff" opacity=".55" filter="url(#gl)"/>'
            f'<path d="{star}" fill="#fff"/>'
            f'<path d="{star}" fill="#fff" transform="rotate(45) scale(.42)"/>'
            f'<circle r="{r * .1}" fill="#fff"/></g>')


def c():
    """Mirror-chrome pointer flying over a neon grid in front of a striped sunset sun."""
    hz = 642                                   # horizon
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.uniform(110, 914):.0f}" cy="{rnd.uniform(110, 430):.0f}" r="{rnd.choice([1.6, 2, 2, 2.6, 3.4]):.1f}" '
        f'fill="#fff" opacity="{rnd.uniform(.35, .95):.2f}"/>' for _ in range(70))
    # grid
    vp = (512, hz)
    rays = "".join(f"M{vp[0] + i * 9:.0f} {hz}L{vp[0] + i * 150:.0f} 1024" for i in range(-9, 10))
    rows = "".join(f"M0 {hz + 390 * (k / 9) ** 2.1:.1f}H1024" for k in range(1, 10))
    grid = rays + rows
    sun_cx, sun_cy, sun_r = 560, 440, 250
    slices = "".join(f'<rect x="0" y="{y}" width="1024" height="{h}" fill="#000"/>'
                     for y, h in [(456, 7), (492, 11), (530, 15), (570, 19), (612, 24)])

    pts = _place(ARROW, 330, 222, 5.2, -6)
    outer, normals = _offset(pts, 26)
    face_d = _poly(pts)
    outer_d = _poly(outer)
    ys = [p[1] for p in pts]
    y0, y1 = min(ys), max(ys)
    hy = y0 + (y1 - y0) * .5
    # bevel facets, flat airbrushed tones chosen by which way each edge faces
    n = len(pts)
    facets = []
    for i in range(n):
        nx, ny = normals[i]
        quad = [outer[i], outer[(i + 1) % n], pts[(i + 1) % n], pts[i]]
        lit = -nx * .62 - ny * .78
        if ny > .35:        # looks down: catches the hot ground
            cA, cB = _ramp(["#ff4fa3", "#ffb35c", "#fff0b8"], .5 + .5 * nx), "#7a1466"
        else:
            cA = _ramp(["#150a52", "#2a3fc4", "#62c6ff", "#eaffff"], .5 + .5 * lit)
            cB = _ramp(["#0b0434", "#1c2a9a", "#3aa0f0", "#bff2ff"], .5 + .5 * lit)
        gid = f"fc{i}"
        facets.append((lin(gid, [(0, cA), (1, cB)], x1=quad[0][0], y1=quad[0][1], x2=quad[1][0], y2=quad[1][1], user=True),
                       f'<path d="{_poly(quad)}" fill="url(#{gid})" stroke="url(#{gid})" stroke-width="1"/>'))
    x0 = pts[0][0]
    ridge = [(-40, 14), (20, 4), (58, -30), (84, -8), (122, -52), (160, -6), (196, -26), (232, 8), (280, -18), (330, 10), (460, 0)]
    wave = "M" + "L".join(f"{x0 + dx:.0f} {hy + dy:.0f}" for dx, dy in ridge) + "V1024H0Z"

    defs = "".join([
        lin("sky", [(0, "#070322"), (.3, "#160a4e"), (.58, "#3d1183"), (.8, "#8a1f8e"), (.93, "#e2476a"), (1, "#ff9a4a")],
            y1=100, y2=hz, user=True),
        lin("sunG", [(0, "#fff68a"), (.35, "#ffc94a"), (.62, "#ff7a45"), (.85, "#f23b78"), (1, "#b01e9a")]),
        rad("sunGlow", [(0, "#ff7a45", .7), (.6, "#ff3f8e", .28), (1, "#ff3f8e", 0)]),
        lin("ground", [(0, "#2a0b55"), (.25, "#12052e"), (1, "#04010c")], y1=hz, y2=1024, user=True),
        lin("gridG", [(0, "#ff4fd8"), (.5, "#4de8ff"), (1, "#4de8ff")], y1=hz, y2=930, user=True),
        f'<mask id="sunM" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024"><rect width="1024" height="1024" fill="#fff"/>{slices}</mask>',
        # chrome face: cold sky above the horizon line, hot ground below
        lin("chSky", [(0, "#0a0840"), (.2, "#1a34b8"), (.5, "#3fa8ff"), (.78, "#c4f1ff"), (.94, "#ffffff"), (1, "#ffffff")], y1=y0, y2=hy + 10, user=True),
        lin("chGnd", [(0, "#06011a"), (.1, "#1c0646"), (.22, "#6a1590"), (.36, "#e0348a"), (.5, "#ff7c4d"), (.64, "#ffd77a"), (.76, "#fffbe0"),
                      (.8, "#ffffff"), (.805, "#7a1466"), (.9, "#f2488f"), (1, "#ffb86b")],
            y1=hy - 40, y2=y1, user=True),
        lin("edgeG", [(0, "#ffffff"), (.5, "#8fe6ff"), (1, "#ff8ad0")], x1=0, y1=y0, x2=0, y2=y1, user=True),
        f'<clipPath id="faceC"><path d="{face_d}"/></clipPath>',
        "".join(f[0] for f in facets),
        blur("gl", 12), blur("b3", 3), blur("b8", 8), blur("b22", 22), blur("b40", 40),
        f"""<filter id="air" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="5"/>
<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.2 0 0 0 -1.05"/>
</filter>""",
    ])
    bg = (f'<rect width="1024" height="1024" fill="url(#sky)"/>{stars}'
          f'<circle cx="{sun_cx}" cy="{sun_cy}" r="{sun_r * 1.7}" fill="url(#sunGlow)"/>'
          f'<g mask="url(#sunM)"><circle cx="{sun_cx}" cy="{sun_cy}" r="{sun_r}" fill="url(#sunG)"/></g>'
          f'<rect y="{hz}" width="1024" height="{1024 - hz}" fill="url(#ground)"/>'
          f'<ellipse cx="{sun_cx}" cy="{hz}" rx="430" ry="46" fill="#ff5a8a" opacity=".5" filter="url(#b22)"/>'
          f'<path d="{grid}" stroke="#ff4fd8" stroke-width="9" fill="none" opacity=".55" filter="url(#b8)"/>'
          f'<path d="{grid}" stroke="url(#gridG)" stroke-width="3.2" fill="none"/>'
          f'<path d="M0 {hz}H1024" stroke="#ffd0f2" stroke-width="12" opacity=".7" filter="url(#b8)"/>'
          f'<path d="M0 {hz}H1024" stroke="#fff" stroke-width="3"/>')
    art = "".join([
        # glow and floor reflection
        f'<path d="{outer_d}" fill="#ff3fc0" opacity=".55" filter="url(#b40)"/>',
        f'<path d="{outer_d}" fill="#3fe0ff" opacity=".5" filter="url(#b22)" transform="translate(-8 -8)"/>',
        f'<path d="{outer_d}" fill="#07021c" stroke="#07021c" stroke-width="12" stroke-linejoin="round"/>',
        "".join(f[1] for f in facets),
        f'<path d="{face_d}" fill="url(#chSky)"/>',
        f'<g clip-path="url(#faceC)">'
        f'<path d="M0 {y0 + (hy - y0) * .42}C{pts[0][0] + 80} {y0 + (hy - y0) * .30} {pts[0][0] + 150} {y0 + (hy - y0) * .58} 1024 {y0 + (hy - y0) * .40}'
        f'V{y0 + (hy - y0) * .50}C{pts[0][0] + 160} {y0 + (hy - y0) * .68} {pts[0][0] + 90} {y0 + (hy - y0) * .42} 0 {y0 + (hy - y0) * .54}Z" fill="#0d1a8a" opacity=".55"/>'
        f'<path d="{wave}" fill="url(#chGnd)"/>'
        f'<path d="{wave}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round" opacity=".95"/>'
        f'<path d="M0 {y0 + (hy - y0) * .2}H1024" stroke="#8fd8ff" stroke-width="3" opacity=".5"/>'
        f'</g>',
        f'<path d="{face_d}" fill="none" stroke="url(#edgeG)" stroke-width="3.5" stroke-linejoin="round"/>',
        f'<path d="{outer_d}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2" stroke-linejoin="round"/>',
        _glint(outer[0][0] + 6, outer[0][1] + 12, 72),
        _glint(pts[6][0] + 14, pts[6][1] - 2, 54, 0, .95),
        _glint(pts[2][0] - 2, pts[2][1] + 6, 30, 0, .9),
        '<rect width="1024" height="1024" filter="url(#air)" opacity=".1"/>',
    ])
    return doc(defs, bg, art, rim_top=.5, rim_bottom=.2)


# ---------------------------------------------------------------------------------------------------------
# 4. Blueprint
# ---------------------------------------------------------------------------------------------------------

def _dim(x1, y1, x2, y2, col, w=3, head=22):
    """Dimension line with a filled arrowhead at each end."""
    a = math.atan2(y2 - y1, x2 - x1)
    out = [f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="{w}" fill="none"/>']
    for (x, y, d) in ((x1, y1, a), (x2, y2, a + math.pi)):
        p1 = (x + head * math.cos(d + .2), y + head * math.sin(d + .2))
        p2 = (x + head * math.cos(d - .2), y + head * math.sin(d - .2))
        out.append(f'<path d="M{x} {y}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}Z" fill="{col}"/>')
    return "".join(out)


def d():
    """Engineering drawing: a cine camera in side elevation, its lens axis tracking a pointer."""
    W, C = "#f3f9ff", "#9bdcff"
    font = 'font-family="Menlo, Monaco, Courier New, monospace"'
    g = 824 / 40
    fine = "".join(f"M{100 + i * g:.1f} 0V1024M0 {100 + i * g:.1f}H1024" for i in range(41) if i % 5)
    major = "".join(f"M{100 + i * g:.1f} 0V1024M0 {100 + i * g:.1f}H1024" for i in range(0, 41, 5))

    bx, by, bw, bh = 214, 458, 330, 226          # body
    rr, r1, r2 = 84, (296, 374), (480, 374)      # reels
    ax = by + 104                                # lens axis
    hood = [(602, ax - 54), (694, ax - 92), (694, ax + 92), (602, ax + 54)]
    cur = _place(ARROW, 766, ax - 62, 1.42, 0)

    def cl(d_):
        return f'<path d="{d_}" stroke="{C}" stroke-width="3" fill="none" stroke-dasharray="30 8 5 8"/>'

    def txt(x, y, s, size=21, anchor="middle", col=C, rot=None, weight=500):
        tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
        return (f'<text x="{x}" y="{y}" {font} font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
                f'fill="{col}" letter-spacing="1.5"{tr}>{s}</text>')

    hatch = "".join(f"M{560 + k * 16} {ax - 110}L{560 + k * 16 - 220} {ax + 110}" for k in range(0, 24))
    obj = f'fill="none" stroke="{W}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
    thin = f'fill="none" stroke="{W}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'

    defs = "".join([
        rad("bp", [(0, "#1c5fc4"), (.6, "#134aa3"), (1, "#0c357d")], cx=.45, cy=.4, r=.8),
        f'<clipPath id="hoodC"><path d="{_poly(hood)}"/></clipPath>',
        f'<clipPath id="bodyC"><path d="{_rr(bx, by + bh - 52, bw, 52, 4)}"/></clipPath>',
        f"""<filter id="bpm" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".008" numOctaves="4" seed="6"/>
<feColorMatrix type="matrix" values="0 0 0 0 .85  0 0 0 0 .93  0 0 0 0 1  1.4 0 0 0 -.62"/>
</filter>
<filter id="bpg" {FULL}>
<feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="3"/>
<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.6 0 0 0 -1.35"/>
</filter>""",
    ])
    bg = (f'<rect width="1024" height="1024" fill="url(#bp)"/>'
          f'<rect width="1024" height="1024" filter="url(#bpm)" opacity=".16"/>'
          f'<path d="{fine}" stroke="#bfe6ff" stroke-width="1.4" opacity=".13" fill="none"/>'
          f'<path d="{major}" stroke="#bfe6ff" stroke-width="2" opacity=".26" fill="none"/>'
          f'<rect width="1024" height="1024" filter="url(#bpg)" opacity=".12"/>')

    art = "".join([
        # sheet frame
        f'<path d="{T}" fill="none" stroke="{C}" stroke-width="2.5" opacity=".7" transform="translate(512 512) scale(.945) translate(-512 -512)"/>',
        # faint hatching: lens hood section and the base rail of the body
        f'<g clip-path="url(#hoodC)"><path d="{hatch}" stroke="{C}" stroke-width="2.5" opacity=".55" fill="none"/></g>',
        f'<g clip-path="url(#bodyC)"><path d="{"".join(f"M{bx - 60 + k * 16} {by + bh}l60 -60" for k in range(0, 26))}" stroke="{C}" stroke-width="2.5" opacity=".4" fill="none"/></g>',
        # centre lines
        cl(f"M{r1[0] - rr - 26} {r1[1]}H{r2[0] + rr + 26}"), cl(f"M{r1[0]} {r1[1] - rr - 26}V{r1[1] + rr + 22}"),
        cl(f"M{r2[0]} {r2[1] - rr - 26}V{r2[1] + rr + 22}"), cl(f"M{bx - 36} {ax}H{cur[0][0] + 96}"),
        # field of view, tracking the pointer
        f'<path d="M694 {ax - 92}L{cur[0][0] + 104} {ax - 150}M694 {ax + 92}L{cur[0][0] + 104} {ax + 150}" stroke="{C}" stroke-width="3" stroke-dasharray="12 9" fill="none"/>',
        # the camera
        f'<circle cx="{r1[0]}" cy="{r1[1]}" r="{rr}" {obj}/><circle cx="{r2[0]}" cy="{r2[1]}" r="{rr}" {obj}/>',
        f'<circle cx="{r1[0]}" cy="{r1[1]}" r="58" {thin} stroke-dasharray="14 9"/><circle cx="{r2[0]}" cy="{r2[1]}" r="46" {thin} stroke-dasharray="14 9"/>',
        f'<circle cx="{r1[0]}" cy="{r1[1]}" r="17" {thin}/><circle cx="{r2[0]}" cy="{r2[1]}" r="17" {thin}/>',
        f'<path d="{_rr(bx, by, bw, bh, 18)}" {obj}/>',
        f'<path d="M{bx} {by + bh - 52}H{bx + bw}" {thin}/>',
        f'<path d="{_rr(bx + bw, ax - 44, 58, 88, 3)}" {obj}/>',
        f'<path d="{_poly(hood)}" {obj}/>',
        f'<circle cx="{bx + 78}" cy="{by + 92}" r="34" {thin}/><circle cx="{bx + 78}" cy="{by + 92}" r="12" {thin}/>',
        f'<path d="{_rr(bx + 196, by + 30, 104, 62, 8)}" {thin}/>',
        f'<circle cx="{bx + 248}" cy="{by + 61}" r="14" {thin}/>',
        f'<path d="M{bx + 120} {by + bh}l16 40h78l16 -40" {thin}/>',
        # the pointer
        f'<path d="{_rpoly(cur, 4)}" {obj}/>',
        # dimensions
        f'<path d="M{bx} {by + bh + 14}V{by + bh + 100}M694 {ax + 106}V{by + bh + 100}" stroke="{C}" stroke-width="2.5" fill="none"/>',
        _dim(bx, by + bh + 84, 694, by + bh + 84, C),
        txt((bx + 694) / 2, by + bh + 74, "480", 24),
        f'<path d="M{r1[0] - 12} {r1[1] - rr}H146M{bx - 12} {by + bh}H146" stroke="{C}" stroke-width="2.5" fill="none"/>',
        _dim(162, r1[1] - rr, 162, by + bh, C),
        txt(152, (r1[1] - rr + by + bh) / 2, "394", 24, rot=-90),
        # leader: reel diameter
        f'<path d="M{r2[0] + rr * .7071:.1f} {r2[1] - rr * .7071:.1f}L{r2[0] + 150} {r2[1] - 150}H{r2[0] + 250}" stroke="{C}" stroke-width="2.5" fill="none"/>',
        f'<circle cx="{r2[0] + rr * .7071:.1f}" cy="{r2[1] - rr * .7071:.1f}" r="5" fill="{C}"/>',
        txt(r2[0] + 156, r2[1] - 160, "2× ⌀168", 22, "start"),
        txt(cur[0][0] + 44, ax - 166, "TRACK", 20, "middle"),
        txt(cur[0][0] + 42, ax + 186, "FIG. A", 18, "middle"),
        # title block
        f'<path d="M592 796H842V856H592ZM592 826H842M754 796V856" fill="none" stroke="{W}" stroke-width="3"/>',
        txt(600, 818, "SCREENCAP", 18, "start", W, weight=700), txt(762, 818, "REV H", 15, "start", C),
        txt(600, 848, "CINE REC · ELEV", 14, "start", C), txt(762, 848, "1:4", 15, "start", C),
    ])
    return doc(defs, bg, art, rim_top=0, rim_bottom=0, rim_dark=.12)


START = 48
VARIANTS = [("Ink and watercolour", a), ("Two-colour risograph", b), ("Synthwave chrome", c), ("Blueprint", d)]
