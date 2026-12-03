#!/usr/bin/env python3
"""The app icons in use, and how they get into each app.

    python3 install.py preview            # /tmp/app-icons/final/: every icon, macOS and full-bleed
    python3 install.py [app...]           # writes icon files into ~/repos/<app> (default: all)

Tab keeps its own mascot icon and is not drawn here. Needs rsvg-convert, sips and iconutil.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

# app -> (module, function): the concept chosen for each app.
FINAL = {
    "snapshot": ("snapshot_h", "a"),          # ink and watercolour
    "screencap": ("screencap_h", "b"),        # two-colour risograph
    "filmatte": ("filmatte", "v9"),           # jog wheel over transport keys
    "superroutine": ("superroutine_h", "d"),  # blueprint
    "macbox": ("macbox", "v4"),               # game cartridge
}
REPOS = Path.home() / "repos"
CACHE = Path(tempfile.gettempdir()) / "app-icons-masters"
MAC_SIZES = [(16, 1), (16, 2), (32, 1), (32, 2), (128, 1), (128, 2), (256, 1), (256, 2), (512, 1), (512, 2)]


def svg(app, platform="macos"):
    """macos: the tile with its margin and shadow on the 1024 canvas. ios: the same artwork full-bleed."""
    module, fn = FINAL[app]
    lib.PLATFORM = platform
    try:
        return getattr(__import__(module), fn)()
    finally:
        lib.PLATFORM = "macos"


def master(app, platform="macos"):
    """The 1024px render every size is scaled from, so grain and fine lines shrink smoothly."""
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / f"{app}-{platform}.png"
    subprocess.run(["rsvg-convert", "-w", "1024", "-h", "1024", "-o", str(out)], input=svg(app, platform).encode(), check=True)
    return out


def png(app, px, out, platform="macos"):
    out.parent.mkdir(parents=True, exist_ok=True)
    src = CACHE / f"{app}-{platform}.png"
    if not src.exists():
        master(app, platform)
    if px == 1024:
        shutil.copyfile(src, out)
    else:
        subprocess.run(["sips", "-z", str(px), str(px), str(src), "--out", str(out)], check=True, capture_output=True)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def contents(folder, images):
    for stale in folder.glob("*.png"):
        if stale.name not in {i["filename"] for i in images}:
            stale.unlink()
    write(folder / "Contents.json", json.dumps({"images": images, "info": {"author": "xcode", "version": 1}}, indent=2) + "\n")


def mac_appiconset(app, folder):
    images = []
    for pt, scale in MAC_SIZES:
        name = f"icon_{pt}x{pt}{'@2x' if scale == 2 else ''}.png"
        png(app, pt * scale, folder / name)
        images.append({"filename": name, "idiom": "mac", "scale": f"{scale}x", "size": f"{pt}x{pt}"})
    contents(folder, images)


def ios_appiconset(app, folder):
    png(app, 1024, folder / "AppIcon.png", "ios")
    contents(folder, [{"filename": "AppIcon.png", "idiom": "universal", "platform": "ios", "size": "1024x1024"}])


def icns(app, out):
    with tempfile.TemporaryDirectory() as tmp:
        iconset = Path(tmp) / "AppIcon.iconset"
        for pt, scale in MAC_SIZES:
            png(app, pt * scale, iconset / f"icon_{pt}x{pt}{'@2x' if scale == 2 else ''}.png")
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(out)], check=True)


def icon_composer(app, folder, paper):
    """An Icon Composer .icon holding the artwork as one full-bleed picture, with the system's glass,
    shine and shadow turned off so the print stays a print. paper is the tile colour behind it."""
    if folder.exists():
        shutil.rmtree(folder)
    png(app, 1024, folder / "Assets" / "Artwork.png", "ios")
    r, g, b = (int(paper[i:i + 2], 16) / 255 for i in (1, 3, 5))
    spec = {
        "fill": {"solid": f"srgb:{r:.5f},{g:.5f},{b:.5f},1.00000"},
        "groups": [{
            "layers": [{"glass": False, "image-name": "Artwork.png", "name": "Artwork"}],
            "shadow": {"kind": "none", "opacity": 0.5},
            "specular": False,
            "translucency": {"enabled": False, "value": 0.5},
        }],
        "supported-platforms": {"squares": ["macOS"]},
    }
    write(folder / "icon.json", json.dumps(spec, indent=2) + "\n")


def install(app):
    if app in FINAL:
        master(app)
        master(app, "ios")
    if app == "snapshot":
        root = REPOS / "snapshot"
        write(root / "Snapshot/Snapshot-icon.svg", svg(app))
        mac_appiconset(app, root / "Snapshot/Assets.xcassets/AppIcon.appiconset")
        if (root / "media").is_dir():
            png(app, 512, root / "media/icon.png")
    elif app == "screencap":
        root = REPOS / "screencap"
        write(root / "design/icon/AppIcon.svg", svg(app))
        (root / "design/icon/AppIconDark.svg").unlink(missing_ok=True)
        icon_composer(app, root / "Screencap/Resources/AppIcon.icon", "#f3eddf")
    elif app == "filmatte":
        root = REPOS / "filmatte"
        write(root / "design/icon/AppIcon.svg", svg(app))
        mac_appiconset(app, root / "Filmatte/Resources/Assets.xcassets/AppIcon.appiconset")
    elif app == "superroutine":
        root = REPOS / "superroutine"
        write(root / "design/icon/AppIcon.svg", svg(app))
        write(root / "design/icon/AppIcon-iOS.svg", svg(app, "ios"))
        (root / "design/icon/AppIconDark-iOS.svg").unlink(missing_ok=True)
        mac_appiconset(app, root / "macos/Superroutine/Assets.xcassets/AppIcon.appiconset")
        ios_appiconset(app, root / "ios/Superroutine/Assets.xcassets/AppIcon.appiconset")
    elif app == "macbox":
        root = REPOS / "macbox"
        write(root / "design/icon/AppIcon.svg", svg(app))
        icns(app, root / "design/icon/AppIcon.icns")
    elif app == "subscriptionkit":
        # The subscribe screen lists the subscription's apps with their icons (<id>.png, 256px).
        res = REPOS / "subscriptionkit/Sources/HugoSubscription/Resources"
        for a in ("filmatte", "screencap", "superroutine", "macbox"):
            master(a)
            png(a, 256, res / f"{a}.png")
    else:
        sys.exit(f"unknown app {app}")
    print(f"installed {app}")


def preview(out=Path("/tmp/app-icons/final")):
    out.mkdir(parents=True, exist_ok=True)
    for app in FINAL:
        for platform in ("macos", "ios"):
            shutil.copyfile(master(app, platform), out / f"{app}-{platform}.png")
        for px in (64, 32, 16):
            png(app, px, out / f"{app}-{px}.png")
    print(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["preview"]:
        preview()
    else:
        for a in args or [*FINAL, "subscriptionkit"]:
            install(a)
