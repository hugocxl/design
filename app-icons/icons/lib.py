"""Shared helpers for the bespoke app icons. Canvas is 1024x1024; the macOS tile is the 824px squircle T (100..924)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from generate import squircle, TILE  # noqa: E402

T = squircle(TILE[0], TILE[0], TILE[1] - TILE[0])


def blur(fid, sd, dy=0, pad=40):
    off = f'<feOffset dy="{dy}"/>' if dy else ""
    return (f'<filter id="{fid}" x="-{pad}%" y="-{pad}%" width="{100 + 2 * pad}%" height="{100 + 2 * pad}%">'
            f'<feGaussianBlur stdDeviation="{sd}"/>{off}</filter>')


def lin(gid, stops, x1=0, y1=0, x2=0, y2=1, user=False):
    units = ' gradientUnits="userSpaceOnUse"' if user else ""
    s = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>"
                for o, c, *a in stops)
    return f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{units}>{s}</linearGradient>'


def rad(gid, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None):
    f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
    s = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>"
                for o, c, *a in stops)
    return f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}"{f}>{s}</radialGradient>'


PLATFORM = "macos"  # "ios" draws the same artwork full-bleed: the tile fills the canvas and the system masks it


def doc(defs, background, art, rim_top=.6, rim_bottom=.18, rim_dark=0):
    """The tile (shadow, background clipped to the squircle, edge light) with the artwork on top."""
    if PLATFORM == "ios":
        # No tile shadow or edge light; the 824px tile square scales up to the whole 1024px canvas.
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs>
<clipPath id="tileClip"><rect x="100" y="100" width="824" height="824"/></clipPath>
{defs}
</defs>
<g transform="translate(512 512) scale({1024 / 824:.6f}) translate(-512 -512)">
<g clip-path="url(#tileClip)">
{background}
{art}
</g>
</g>
</svg>"""
    dark = f'<path d="{T}" fill="none" stroke="#000" stroke-opacity="{rim_dark}" stroke-width="3"/>' if rim_dark else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs>
<clipPath id="tileClip"><path d="{T}"/></clipPath>
{blur("tileShadow", 18, 14)}
{lin("rim", [(0, "#fff", rim_top), (.25, "#fff", .06), (.75, "#fff", 0), (1, "#fff", rim_bottom)])}
{defs}
</defs>
<path d="{T}" fill="#000" fill-opacity=".34" filter="url(#tileShadow)"/>
<g clip-path="url(#tileClip)">
{background}
{art}
<path d="{T}" fill="none" stroke="url(#rim)" stroke-width="9"/>
{dark}
</g>
</svg>"""
