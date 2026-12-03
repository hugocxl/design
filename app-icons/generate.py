#!/usr/bin/env python3
"""The @hugocxl app icon family: one generator for every app's icon.

Every icon is built the same way: a macOS squircle in the app's own colour (a
three-stop vertical gradient, a soft sheen from the top, a bright rim along the
top edge and fine grain), and one simple glyph made of frosted white glass with
the same bevel, top highlight and drop shadow, plus one small glossy accent.
Light always comes from the top. Only the colour and the glyph change per app.

    python3 generate.py preview           # renders /tmp/app-icons/contact-sheet.png
    python3 generate.py install [app...]  # writes SVG sources and icons into each repo

Needs rsvg-convert (brew install librsvg) and macOS's iconutil.
"""
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANVAS, INK, ACCENT = "#f8f8f8", "#151515", "#f31a7c"
STROKE = 64  # glyph stroke weight on the 1024 canvas, shared by every app
TILE = (100, 924)  # macOS icon grid: an 824pt tile centred on a 1024pt canvas


def squircle(x0, y0, size, n=5.0, steps=256):
    """A continuous-corner superellipse, closer to Apple's tile than a rounded rect."""
    r = size / 2
    cx, cy = x0 + r, y0 + r
    pts = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        c, s = math.cos(t), math.sin(t)
        x = cx + r * math.copysign(abs(c) ** (2 / n), c)
        y = cy + r * math.copysign(abs(s) ** (2 / n), s)
        pts.append(f"{x:.2f} {y:.2f}")
    return "M" + " L".join(pts) + " Z"


# Glyphs draw on the 1024 canvas around (512, 512) with three paints:
# fg (the frosted glass glyph), cut (details set into the glass) and accent (the glossy part).

def tab(p):
    # Tab's ghost, kept from its previous icon, in pearl glass with dark eyes.
    body = ("M117 165C154 130 201 134 247 137C293 140 341 91 389 77C405 72 417 82 413 99C404 138 389 163 393 194"
            "C400 233 419 274 405 321C396 352 376 367 355 377C344 409 316 429 292 412L270 395C247 400 228 399 207 394"
            "L184 412C156 431 127 408 122 377C82 351 69 314 75 267C80 223 88 193 117 165Z")
    # The ghost has its own coordinates, so its gradients use its bounding box.
    fg = p["fg"].replace("#glass", "#glassBox")
    return f"""
  <g transform="translate(512 504) scale(1.26) translate(-244 -262)">
    <path d="{body}" fill="{fg}"/>
    <rect x="168" y="208" width="46" height="92" rx="23" fill="{p['cut']}"/>
    <rect x="270" y="205" width="46" height="92" rx="23" fill="{p['cut']}"/>
  </g>"""


def snapshot(p):
    # Two viewfinder corners and the captured shot, kept from Quickshot's icon.
    w = STROKE
    return f"""
  <g fill="none" stroke="{p['fg']}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">
    <path d="M484 296H352Q296 296 296 352V484"/>
    <path d="M540 728H672Q728 728 728 672V540"/>
  </g>
  <rect x="412" y="412" width="200" height="200" rx="34" transform="rotate(45 512 512)" fill="{p['accent']}"/>"""


def screencap(p):
    # A record button: the glass ring and the glossy dot.
    return f"""
  <circle cx="512" cy="512" r="{212 - STROKE / 2}" fill="none" stroke="{p['fg']}" stroke-width="{STROKE}"/>
  <circle cx="512" cy="512" r="104" fill="{p['accent']}"/>"""


def filmatte(p):
    # A clapperboard, open, with a glossy play mark on the slate.
    stripes = "".join(
        f'<path d="M{x} 0H{x + 56}L{x + 20} 76H{x - 36}Z" fill="{p["cut"]}"/>' for x in (92, 212, 332))
    return f"""
  <g transform="translate(288 384) rotate(-13 0 76)">
    <rect x="0" y="0" width="448" height="76" rx="22" fill="{p['fg']}"/>
    <g clip-path="url(#arm)">{stripes}</g>
  </g>
  <rect x="288" y="480" width="448" height="264" rx="44" fill="{p['fg']}"/>
  <path d="M478 548L586 612L478 676Z" fill="{p['accent']}" stroke="{p['accent']}" stroke-width="24" stroke-linejoin="round"/>"""


def filmatte_defs():
    return '<clipPath id="arm"><rect x="0" y="0" width="448" height="76" rx="22"/></clipPath>'


def superroutine(p):
    # Today: a glossy sun rising over a glass horizon, with three rays.
    w = STROKE
    rays = []
    for angle in (180 - 34, 90, 34):
        a = math.radians(angle)
        x1, y1 = 512 + 196 * math.cos(a), 600 - 196 * math.sin(a)
        x2, y2 = 512 + 250 * math.cos(a), 600 - 250 * math.sin(a)
        rays.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"/>')
    return f"""
  <path d="M370 600A142 142 0 0 1 654 600Z" fill="{p['accent']}"/>
  <g fill="none" stroke="{p['fg']}" stroke-width="{w}" stroke-linecap="round">
    <path d="M300 664H724"/>
    {''.join(rays)}
  </g>"""


def macbox(p):
    # A game controller, kept from MacBox's icon, with glossy buttons.
    body = ("M392 380H632C700 380 744 420 756 488L780 628C790 690 744 724 702 712C672 704 652 676 628 640"
            "H396C372 676 352 704 322 712C280 724 234 690 244 628L268 488C280 420 324 380 392 380Z")
    return f"""
  <path d="{body}" fill="{p['fg']}"/>
  <path d="M384 472V552M344 512H424" stroke="{p['cut']}" stroke-width="30" stroke-linecap="round"/>
  <circle cx="610" cy="486" r="27" fill="{p['accent']}"/>
  <circle cx="664" cy="538" r="27" fill="{p['accent']}"/>"""


GLYPHS = {
    "tab": (tab, None),
    "snapshot": (snapshot, None),
    "screencap": (screencap, None),
    "filmatte": (filmatte, filmatte_defs),
    "superroutine": (superroutine, None),
    "macbox": (macbox, None),
}
NAMES = {"tab": "Tab", "snapshot": "Snapshot", "screencap": "Screencap", "filmatte": "Filmatte",
         "superroutine": "Superroutine", "macbox": "MacBox"}

# Per app: the tile's three stops (top, middle, bottom), its dark-appearance stops,
# the glass tint at the bottom of the glyph, the cut colour, and the accent's three stops.
CRANBERRY = ("#ff7ab5", ACCENT, "#c40a5c")
APPS = {
    "tab": dict(tile=("#4a4a50", "#2a2a2e", "#121214"), dark=("#2a2a2e", "#18181b", "#0b0b0c"),
                glass="#c9cde6", iris=0.8, cut="#1b1d24", accent=CRANBERRY),
    "snapshot": dict(tile=("#ff6aa8", ACCENT, "#b5084f"), dark=("#5a1033", "#3a0a22", "#1d0511"),
                     glass="#ffc4dd", iris=0.0, cut="#7a0a3a", accent=("#ffffff", "#ffd2e6", "#ff8fc0")),
    "screencap": dict(tile=("#4aa8ff", "#1a6cf0", "#0b3fb8"), dark=("#123a74", "#0b2550", "#06142c"),
                      glass="#bcd6ff", iris=0.0, cut="#0b2f80", accent=CRANBERRY),
    "filmatte": dict(tile=("#7d6cff", "#4f3ae6", "#2a1a9e"), dark=("#2c2468", "#1c1648", "#0e0b26"),
                     glass="#cbc1ff", iris=0.0, cut="#3a28b8", accent=CRANBERRY),
    "superroutine": dict(tile=("#ffc35a", "#ff9530", "#e8620f"), dark=("#5c3410", "#3d220a", "#1f1105"),
                         glass="#ffdcb0", iris=0.0, cut="#a84a08", accent=("#fff7c9", "#ffd84a", "#ffae1a")),
    "macbox": dict(tile=("#3fe0b8", "#13b38f", "#08765f"), dark=("#0f4a3e", "#0a3029", "#051a16"),
                   glass="#b4efdd", iris=0.0, cut="#0a5c4a", accent=CRANBERRY),
}


def glass_filter(fid, shadow_color, shadow_opacity, depth, small):
    """The shared glass treatment: drop shadow, bright top edge, darker bottom edge, thin rim."""
    shadow = "" if small else f"""
    <feGaussianBlur in="SourceAlpha" stdDeviation="{depth}" result="sb"/>
    <feOffset in="sb" dy="{depth}" result="so"/>
    <feFlood flood-color="{shadow_color}" flood-opacity="{shadow_opacity}"/>
    <feComposite in2="so" operator="in" result="shadow"/>"""
    return f"""
  <filter id="{fid}" filterUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024" color-interpolation-filters="sRGB">{shadow}
    <feOffset in="SourceAlpha" dy="7" result="down"/>
    <feComposite in="SourceAlpha" in2="down" operator="out" result="topEdge"/>
    <feGaussianBlur in="topEdge" stdDeviation="2.5" result="topBlur"/>
    <feFlood flood-color="#ffffff" flood-opacity="1"/>
    <feComposite in2="topBlur" operator="in" result="hi"/>
    <feOffset in="SourceAlpha" dy="-8" result="up"/>
    <feComposite in="SourceAlpha" in2="up" operator="out" result="bottomEdge"/>
    <feGaussianBlur in="bottomEdge" stdDeviation="4" result="bottomBlur"/>
    <feFlood flood-color="{shadow_color}" flood-opacity=".38"/>
    <feComposite in2="bottomBlur" operator="in" result="lo"/>
    <feMorphology in="SourceAlpha" operator="erode" radius="2.5" result="eroded"/>
    <feComposite in="SourceAlpha" in2="eroded" operator="out" result="rimEdge"/>
    <feFlood flood-color="#ffffff" flood-opacity=".45"/>
    <feComposite in2="rimEdge" operator="in" result="rim"/>
    <feMerge result="edges"><feMergeNode in="lo"/><feMergeNode in="rim"/><feMergeNode in="hi"/></feMerge>
    <feComposite in="edges" in2="SourceAlpha" operator="in" result="edgesIn"/>
    <feMerge>{'' if small else '<feMergeNode in="shadow"/>'}<feMergeNode in="SourceGraphic"/><feMergeNode in="edgesIn"/></feMerge>
  </filter>"""


def svg(app, variant="light", platform="macos", small=False):
    """One icon as SVG. platform 'macos' draws the tile and its shadow on the 1024 grid;
    'ios' fills the square edge to edge (the system masks it). variant 'dark' is the
    dark appearance: the tile goes deep and the glass stays."""
    c = APPS[app]
    stops = c["dark"] if variant == "dark" else c["tile"]
    draw, extra_defs = GLYPHS[app]
    if platform == "ios":
        shape = '<rect width="1024" height="1024"/>'
        top, bottom = 0, 1024
        glyph_scale = 1.16
        outer = ""
    else:
        x0, x1 = TILE
        shape = f'<path d="{squircle(x0, x0, x1 - x0)}"/>'
        top, bottom = x0, x1
        glyph_scale = 1.0
        outer = shape.replace("<path", '<path fill="#000" fill-opacity=".32" filter="url(#tileShadow)"')
    if small:
        glyph_scale *= 1.1
    deep = stops[2]

    def paint(fill):
        return shape.replace("/>", f' fill="{fill}"/>')

    layers = [
        # The glass glyph, then a faint iridescent sheen on it, its cut details and the glossy accent.
        f'<g filter="url(#glassFx)">{draw(dict(fg="url(#glass)", cut="none", accent="none"))}</g>',
    ]
    if c["iris"]:
        layers.append(f'<g opacity="{c["iris"]}">{draw(dict(fg="url(#iris)", cut="none", accent="none"))}</g>')
    layers.append(f'<g filter="url(#cutFx)">{draw(dict(fg="none", cut="url(#cut)", accent="none"))}</g>')
    layers.append(f'<g filter="url(#accentFx)">{draw(dict(fg="none", cut="none", accent="url(#accent)"))}</g>')
    grain = "" if small else f'<g filter="url(#grain)" opacity=".07">{paint("#808080")}</g>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
  <title>{NAMES[app]}</title>
  <defs>
    <linearGradient id="tile" x1="0" y1="{top}" x2="0" y2="{bottom}" gradientUnits="userSpaceOnUse">
      <stop stop-color="{stops[0]}"/><stop offset=".5" stop-color="{stops[1]}"/><stop offset="1" stop-color="{stops[2]}"/>
    </linearGradient>
    <radialGradient id="sheen" cx="0" cy="0" r="1" gradientTransform="translate(400 {top}) scale(620 460)" gradientUnits="userSpaceOnUse">
      <stop stop-color="#ffffff" stop-opacity=".28"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="glass" x1="0" y1="300" x2="0" y2="740" gradientUnits="userSpaceOnUse">
      <stop stop-color="#ffffff"/><stop offset=".4" stop-color="#fbfbff" stop-opacity=".95"/><stop offset="1" stop-color="{c['glass']}" stop-opacity=".84"/>
    </linearGradient>
    <linearGradient id="glassBox" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#ffffff"/><stop offset=".4" stop-color="#fbfbff" stop-opacity=".95"/><stop offset="1" stop-color="{c['glass']}" stop-opacity=".84"/>
    </linearGradient>
    <linearGradient id="iris" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#bcd7ff" stop-opacity="0"/><stop offset=".35" stop-color="#b9cbff" stop-opacity=".55"/>
      <stop offset=".65" stop-color="#ffb3d3" stop-opacity=".75"/><stop offset="1" stop-color="#ffcf9a" stop-opacity=".85"/>
    </linearGradient>
    <linearGradient id="cut" x1="0" y1="300" x2="0" y2="740" gradientUnits="userSpaceOnUse">
      <stop stop-color="{c['cut']}" stop-opacity=".85"/><stop offset="1" stop-color="{c['cut']}"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="380" x2="0" y2="660" gradientUnits="userSpaceOnUse">
      <stop stop-color="{c['accent'][0]}"/><stop offset=".55" stop-color="{c['accent'][1]}"/><stop offset="1" stop-color="{c['accent'][2]}"/>
    </linearGradient>
    <filter id="tileShadow" x="-20%" y="-20%" width="140%" height="140%"><feOffset dy="12"/><feGaussianBlur stdDeviation="16"/></filter>
    {glass_filter("glassFx", deep, .55, 22, small)}
    {glass_filter("accentFx", deep, .45, 10, small)}
    <filter id="cutFx" filterUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">
      <feOffset in="SourceAlpha" dy="6" result="d"/><feComposite in="SourceAlpha" in2="d" operator="out" result="e"/>
      <feGaussianBlur in="e" stdDeviation="3" result="eb"/><feFlood flood-color="#000" flood-opacity=".5"/>
      <feComposite in2="eb" operator="in" result="inner"/><feComposite in="inner" in2="SourceAlpha" operator="in" result="innerIn"/>
      <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="innerIn"/></feMerge>
    </filter>
    <filter id="grain" filterUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">
      <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" result="n"/>
      <feColorMatrix in="n" type="saturate" values="0" result="g"/>
      <feComposite in="g" in2="SourceAlpha" operator="in"/>
    </filter>
    <linearGradient id="rimTop" x1="0" y1="{top}" x2="0" y2="{bottom}" gradientUnits="userSpaceOnUse">
      <stop stop-color="#ffffff" stop-opacity=".75"/><stop offset=".22" stop-color="#ffffff" stop-opacity=".08"/>
      <stop offset=".8" stop-color="#ffffff" stop-opacity="0"/><stop offset="1" stop-color="#ffffff" stop-opacity=".22"/>
    </linearGradient>
    <clipPath id="tileClip">{shape}</clipPath>
    {extra_defs() if extra_defs else ''}
  </defs>
  {outer}
  {paint("url(#tile)")}
  {paint("url(#sheen)")}
  {grain}
  <g clip-path="url(#tileClip)">{shape.replace('/>', ' fill="none" stroke="url(#rimTop)" stroke-width="7"/>')}</g>
  <g transform="translate(512 512) scale({glyph_scale}) translate(-512 -512)">
    {chr(10).join(layers)}
  </g>
</svg>
"""


# Rendering

def render(svg_text, px, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px), "-o", str(out)],
                   input=svg_text.encode(), check=True)


MAC_SIZES = [(16, 1), (16, 2), (32, 1), (32, 2), (128, 1), (128, 2), (256, 1), (256, 2), (512, 1), (512, 2)]


def mac_png(app, px, out, variant="light"):
    """Sizes up to 64px use the small artwork: a slightly larger glyph without the soft shadow."""
    render(svg(app, variant, "macos", small=px <= 64), px, out)


def icns(app, out, variant="light"):
    with tempfile.TemporaryDirectory() as tmp:
        iconset = Path(tmp) / "AppIcon.iconset"
        iconset.mkdir()
        for pt, scale in MAC_SIZES:
            name = f"icon_{pt}x{pt}{'@2x' if scale == 2 else ''}.png"
            mac_png(app, pt * scale, iconset / name, variant)
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(out)], check=True)


def mac_appiconset(app, folder):
    """Fills a macOS AppIcon.appiconset with the ten standard sizes."""
    images = []
    for pt, scale in MAC_SIZES:
        name = f"icon_{pt}x{pt}{'@2x' if scale == 2 else ''}.png"
        mac_png(app, pt * scale, folder / name)
        images.append({"filename": name, "idiom": "mac", "scale": f"{scale}x", "size": f"{pt}x{pt}"})
    write_contents(folder, images)


def ios_appiconset(app, folder):
    """A single-size iOS icon with its dark and tinted appearances."""
    render(svg(app, "light", "ios"), 1024, folder / "AppIcon.png")
    render(svg(app, "dark", "ios"), 1024, folder / "AppIconDark.png")
    images = [
        {"filename": "AppIcon.png", "idiom": "universal", "platform": "ios", "size": "1024x1024"},
        {"appearances": [{"appearance": "luminosity", "value": "dark"}],
         "filename": "AppIconDark.png", "idiom": "universal", "platform": "ios", "size": "1024x1024"},
    ]
    write_contents(folder, images)


def write_contents(folder, images):
    for stale in folder.glob("*.png"):
        if stale.name not in {i["filename"] for i in images}:
            stale.unlink()
    (folder / "Contents.json").write_text(
        json.dumps({"images": images, "info": {"author": "xcode", "version": 1}}, indent=2) + "\n")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


# Icon Composer (.icon): the tile fill and each glyph paint as separate layers,
# so macOS 26+ adds its own glass, lighting and dark/tinted appearances.

def icon_composer(app, folder):
    assets = folder / "Assets"
    if folder.exists():
        shutil.rmtree(folder)
    assets.mkdir(parents=True)
    draw, extra_defs = GLYPHS[app]
    defs = extra_defs() if extra_defs else ""
    # The .icon canvas is the tile itself, edge to edge, so the glyph scales up from the 824pt macOS tile.
    scale = 1024 / (TILE[1] - TILE[0])
    c = APPS[app]
    layers = []
    # One SVG layer per paint, top layer first: the accent, the cut details, then the glass glyph.
    # The system adds the glass, specular light and shadows, and keeps them in dark mode.
    for name, paint, color in (("Accent", "accent", c["accent"][1]), ("Cut", "cut", c["cut"]),
                               ("Glyph", "fg", "#ffffff")):
        p = dict(fg="none", cut="none", accent="none")
        p[paint] = color
        body = draw(p)
        if color not in body:
            continue
        write(assets / f"{name}.svg",
              f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">'
              f'<defs>{defs}</defs><g transform="translate(512 512) scale({scale:.5f}) translate(-512 -512)">{body}</g></svg>\n')
        layers.append({"image-name": f"{name}.svg", "name": name})
    spec = {
        "fill-specializations": [
            {"value": {"linear-gradient": [srgb(c["tile"][0]), srgb(c["tile"][2])]}},
            {"appearance": "dark", "value": {"linear-gradient": [srgb(c["dark"][0]), srgb(c["dark"][2])]}},
        ],
        "groups": [{
            "layers": layers,
            "shadow": {"kind": "neutral", "opacity": 0.5},
            "translucency": {"enabled": True, "value": 0.3},
        }],
        "supported-platforms": {"squares": ["macOS"]},
    }
    write(folder / "icon.json", json.dumps(spec, indent=2) + "\n")


def srgb(hex_color):
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return f"srgb:{r:.5f},{g:.5f},{b:.5f},1.00000"


# Per-app installs. Paths are relative to ~/repos.

REPOS = Path.home() / "repos"
HERE = Path(__file__).resolve().parent


def install(app):
    if app == "tab":
        root = REPOS / "tab"
        pkg = root / "macos/packaging"
        # macos/scripts/bundle.sh copies the AppIcon.icns written here; the SVGs are its sources.
        write(pkg / "AppIcon.svg", svg(app, "light"))
        write(pkg / "AppIconSmall.svg", svg(app, "light", small=True))
        write(pkg / "AppIconDark.svg", svg(app, "dark"))
        write(pkg / "AppIconSmallDark.svg", svg(app, "dark", small=True))
        for v, suffix in (("light", ""), ("dark", "Dark")):
            icns(app, pkg / f"AppIcon{suffix}.icns", v)
            mac_png(app, 1024, pkg / f"AppIcon{suffix}.png", v)
        ios = root / "ios/App/Resources/Assets.xcassets/AppIcon.appiconset"
        write(root / "ios/design/icon/AppIcon.svg", svg(app, "light", "ios"))
        write(root / "ios/design/icon/AppIconDark.svg", svg(app, "dark", "ios"))
        ios_appiconset(app, ios)
    elif app == "snapshot":
        root = REPOS / "snapshot"
        write(root / "Snapshot/Snapshot-icon.svg", svg(app, "light"))
        mac_appiconset(app, root / "Snapshot/Assets.xcassets/AppIcon.appiconset")
        if (root / "media").is_dir():
            mac_png(app, 512, root / "media/icon.png")
    elif app == "screencap":
        root = REPOS / "screencap"
        res = root / "Screencap/Resources"
        write(root / "design/icon/AppIcon.svg", svg(app, "light"))
        write(root / "design/icon/AppIconDark.svg", svg(app, "dark"))
        icon_composer(app, res / "AppIcon.icon")
    elif app == "filmatte":
        root = REPOS / "filmatte"
        write(root / "design/icon/AppIcon.svg", svg(app, "light"))
        mac_appiconset(app, root / "Filmatte/Resources/Assets.xcassets/AppIcon.appiconset")
    elif app == "superroutine":
        root = REPOS / "superroutine"
        write(root / "design/icon/AppIcon.svg", svg(app, "light"))
        write(root / "design/icon/AppIcon-iOS.svg", svg(app, "light", "ios"))
        write(root / "design/icon/AppIconDark-iOS.svg", svg(app, "dark", "ios"))
        mac_appiconset(app, root / "macos/Superroutine/Assets.xcassets/AppIcon.appiconset")
        ios_appiconset(app, root / "ios/Superroutine/Assets.xcassets/AppIcon.appiconset")
    elif app == "macbox":
        root = REPOS / "macbox"
        write(root / "design/icon/AppIcon.svg", svg(app, "light"))
        icns(app, root / "design/icon/AppIcon.icns")
    elif app == "subscriptionkit":
        # The subscription gate lists the subscription's apps with their icons (<id>.png, 256px).
        res = REPOS / "subscriptionkit/Sources/HugoSubscription/Resources"
        for a in ("filmatte", "screencap", "superroutine", "macbox"):
            mac_png(a, 256, res / f"{a}.png")
    else:
        sys.exit(f"unknown app {app}")
    print(f"installed {app}")


def preview(out_dir=Path("/tmp/app-icons")):
    """A contact sheet: each icon at 1024 (shown at 256), then at 32 and 16 px, light and dark."""
    out_dir.mkdir(parents=True, exist_ok=True)
    apps = list(GLYPHS)
    cell = 300
    rows = []
    for row, (variant, bg) in enumerate((("light", "#f2f2f2"), ("dark", "#1e1e1e"))):
        y0 = row * 420
        rows.append(f'<rect x="0" y="{y0}" width="{cell * len(apps)}" height="420" fill="{bg}"/>')
        for i, app in enumerate(apps):
            big = out_dir / f"{app}-{variant}-1024.png"
            mac_png(app, 1024, big, variant)
            s32 = out_dir / f"{app}-{variant}-32.png"
            mac_png(app, 32, s32, variant)
            s16 = out_dir / f"{app}-{variant}-16.png"
            mac_png(app, 16, s16, variant)
            x = i * cell
            rows.append(f'<image x="{x + 22}" y="{y0 + 10}" width="256" height="256" href="{big}"/>')
            rows.append(f'<image x="{x + 70}" y="{y0 + 290}" width="32" height="32" href="{s32}"/>')
            rows.append(f'<image x="{x + 130}" y="{y0 + 298}" width="16" height="16" href="{s16}"/>')
            rows.append(f'<image x="{x + 170}" y="{y0 + 274}" width="64" height="64" href="{s32}" style="image-rendering:pixelated"/>')
            color = "#151515" if variant == "light" else "#f8f8f8"
            rows.append(f'<text x="{x + 150}" y="{y0 + 390}" font-family="Helvetica" font-size="20" text-anchor="middle" fill="{color}">{NAMES[app]}</text>')
    # The iOS row.
    y0 = 840
    rows.append(f'<rect x="0" y="{y0}" width="{cell * len(apps)}" height="300" fill="#dcdcdc"/>')
    for i, app in enumerate(apps):
        for j, variant in enumerate(("light", "dark")):
            f = out_dir / f"{app}-ios-{variant}.png"
            render(svg(app, variant, "ios"), 512, f)
            rows.append(f'<clipPath id="c{i}{j}"><rect x="{i * cell + 20 + j * 135}" y="{y0 + 80}" width="125" height="125" rx="28"/></clipPath>')
            rows.append(f'<image x="{i * cell + 20 + j * 135}" y="{y0 + 80}" width="125" height="125" href="{f}" clip-path="url(#c{i}{j})"/>')
    w, h = cell * len(apps), 1140
    sheet = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">' + "".join(rows) + "</svg>")
    (out_dir / "contact-sheet.svg").write_text(sheet)
    subprocess.run(["rsvg-convert", "-o", str(out_dir / "contact-sheet.png"), str(out_dir / "contact-sheet.svg")], check=True)
    print(out_dir / "contact-sheet.png")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if cmd == "preview":
        preview()
    elif cmd == "install":
        # The icons in use are the hand-drawn ones in icons/ (see icons/install.py); the family below
        # was an earlier set and stays only for squircle() and the shared helpers.
        subprocess.run([sys.executable, str(HERE / "icons" / "install.py"), *sys.argv[2:]], check=True)
    else:
        sys.exit(__doc__)
