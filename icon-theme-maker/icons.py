"""Flat-material SVG icon templates.

Design language (from ui-ux-pro-max "Flat Design" style entry):
  - solid fills only: no gradients, no shadows, no strokes-as-decoration
  - simple geometric shapes, small corner radii
  - two-tone depth: a darker shade of the same hue instead of a shadow
All icons are drawn on a 128x128 viewBox.
"""

import math


# ---------------------------------------------------------------- helpers

def _shade(hexcolor: str, factor: float) -> str:
    """factor < 1 darkens, > 1 lightens toward white."""
    h = hexcolor.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if factor <= 1:
        r, g, b = (int(c * factor) for c in (r, g, b))
    else:
        t = factor - 1
        r, g, b = (int(c + (255 - c) * t) for c in (r, g, b))
    return "#{:02X}{:02X}{:02X}".format(min(r, 255), min(g, 255), min(b, 255))


def colors(p: dict) -> dict:
    """Expand the 4 anchor colors into the working palette."""
    return {
        "pr": p["primary"],
        "prd": _shade(p["primary"], 0.78),
        "prl": _shade(p["primary"], 1.25),
        "ac": p["accent"],
        "acd": _shade(p["accent"], 0.78),
        "pa": p["paper"],
        "pad": _shade(p["paper"], 0.82),
        "ink": p["ink"],
        "inkl": _shade(p["ink"], 1.35),
    }


def _svg(body: str) -> str:
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">'
            + body + "</svg>")


def _star_points(cx, cy, ro, ri, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def _gear_teeth(cx, cy, r, w, h, n, fill):
    out = []
    for i in range(n):
        a = i * 360 / n
        out.append(f'<rect x="{cx - w / 2}" y="{cy - r - h}" width="{w}" '
                   f'height="{h * 2}" rx="3" fill="{fill}" '
                   f'transform="rotate({a} {cx} {cy})"/>')
    return "".join(out)


# ---------------------------------------------------------------- icons

def folder(c):
    return _svg(
        f'<path d="M12 30 a8 8 0 0 1 8-8 h30 a8 8 0 0 1 6 3 l7 9 H12 Z" fill="{c["prd"]}"/>'
        f'<rect x="12" y="34" width="104" height="72" rx="8" fill="{c["prd"]}"/>'
        f'<rect x="12" y="46" width="104" height="60" rx="8" fill="{c["pr"]}"/>'
    )


def folder_open(c):
    return _svg(
        f'<path d="M12 30 a8 8 0 0 1 8-8 h30 a8 8 0 0 1 6 3 l7 9 H12 Z" fill="{c["prd"]}"/>'
        f'<rect x="12" y="34" width="104" height="72" rx="8" fill="{c["prd"]}"/>'
        f'<path d="M24 106 L38 54 a8 8 0 0 1 7.7-6 H118 a6 6 0 0 1 5.8 7.5 L110 100 a8 8 0 0 1-7.7 6 Z" fill="{c["pr"]}"/>'
    )


def document(c):
    return _svg(
        f'<path d="M28 18 a8 8 0 0 1 8-8 h44 l20 20 v80 a8 8 0 0 1-8 8 H36 a8 8 0 0 1-8-8 Z" fill="{c["pa"]}" stroke="{c["inkl"]}" stroke-width="4"/>'
        f'<path d="M80 10 l20 20 h-16 a4 4 0 0 1-4-4 Z" fill="{c["ac"]}"/>'
        f'<g fill="{c["pad"]}"><rect x="40" y="48" width="48" height="7" rx="3.5"/>'
        f'<rect x="40" y="64" width="48" height="7" rx="3.5"/>'
        f'<rect x="40" y="80" width="32" height="7" rx="3.5"/></g>'
    )


def image(c):
    return _svg(
        f'<rect x="12" y="20" width="104" height="88" rx="10" fill="{c["prl"]}"/>'
        f'<circle cx="44" cy="48" r="11" fill="{c["ac"]}"/>'
        f'<path d="M12 96 L46 66 L68 84 L92 58 L116 82 v16 a10 10 0 0 1-10 10 H22 a10 10 0 0 1-10-10 Z" fill="{c["prd"]}"/>'
    )


def music(c):
    return _svg(
        f'<rect x="12" y="12" width="104" height="104" rx="14" fill="{c["pr"]}"/>'
        f'<path d="M56 88 V44 a5 5 0 0 1 4-4.9 l26-6 a5 5 0 0 1 6 4.9 V80" fill="none" stroke="{c["pa"]}" stroke-width="9" stroke-linecap="round"/>'
        f'<circle cx="48" cy="88" r="12" fill="{c["pa"]}"/>'
        f'<circle cx="84" cy="80" r="12" fill="{c["pa"]}"/>'
    )


def video(c):
    return _svg(
        f'<rect x="12" y="12" width="104" height="104" rx="14" fill="{c["prd"]}"/>'
        f'<circle cx="64" cy="64" r="38" fill="{c["pr"]}"/>'
        f'<path d="M54 46 L86 64 L54 82 Z" fill="{c["pa"]}"/>'
    )


def archive(c):
    return _svg(
        f'<rect x="14" y="18" width="100" height="26" rx="8" fill="{c["prd"]}"/>'
        f'<rect x="20" y="48" width="88" height="62" rx="8" fill="{c["pr"]}"/>'
        f'<rect x="48" y="58" width="32" height="12" rx="6" fill="{c["pa"]}"/>'
    )


def code(c):
    return _svg(
        f'<rect x="12" y="12" width="104" height="104" rx="14" fill="{c["ink"]}"/>'
        f'<path d="M50 44 L30 64 L50 84" fill="none" stroke="{c["ac"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M78 44 L98 64 L78 84" fill="none" stroke="{c["ac"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M70 36 L58 92" stroke="{c["inkl"]}" stroke-width="9" stroke-linecap="round"/>'
    )


def terminal(c):
    return _svg(
        f'<rect x="12" y="18" width="104" height="92" rx="12" fill="{c["ink"]}"/>'
        f'<rect x="12" y="18" width="104" height="18" rx="12" fill="{c["inkl"]}"/>'
        f'<path d="M30 56 L46 70 L30 84" fill="none" stroke="{c["ac"]}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="56" y="80" width="28" height="9" rx="4.5" fill="{c["pa"]}"/>'
    )


def settings(c):
    return _svg(
        _gear_teeth(64, 64, 34, 14, 9, 8, c["prd"])
        + f'<circle cx="64" cy="64" r="36" fill="{c["pr"]}"/>'
        + f'<circle cx="64" cy="64" r="16" fill="{c["pa"]}"/>'
    )


def trash(c):
    return _svg(
        f'<rect x="50" y="12" width="28" height="12" rx="6" fill="{c["prd"]}"/>'
        f'<rect x="22" y="22" width="84" height="14" rx="7" fill="{c["prd"]}"/>'
        f'<path d="M30 44 h68 l-6 62 a8 8 0 0 1-8 7.4 H44 a8 8 0 0 1-8-7.4 Z" fill="{c["pr"]}"/>'
        f'<g fill="{c["pa"]}"><rect x="48" y="56" width="8" height="42" rx="4"/>'
        f'<rect x="72" y="56" width="8" height="42" rx="4"/></g>'
    )


def home(c):
    return _svg(
        f'<path d="M64 14 L118 60 h-14 v46 a8 8 0 0 1-8 8 H32 a8 8 0 0 1-8-8 V60 H10 Z" fill="{c["pr"]}"/>'
        f'<path d="M64 14 L118 60 H10 Z" fill="{c["prd"]}"/>'
        f'<rect x="52" y="74" width="24" height="40" rx="4" fill="{c["ac"]}"/>'
    )


def download(c):
    return _svg(
        f'<circle cx="64" cy="56" r="44" fill="{c["pr"]}"/>'
        f'<path d="M64 32 v36 M48 54 L64 72 L80 54" fill="none" stroke="{c["pa"]}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="20" y="102" width="88" height="12" rx="6" fill="{c["prd"]}"/>'
    )


def mail(c):
    return _svg(
        f'<rect x="12" y="28" width="104" height="72" rx="10" fill="{c["pr"]}"/>'
        f'<path d="M14 34 L59 70 a8 8 0 0 0 10 0 L114 34" fill="none" stroke="{c["prd"]}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="102" cy="36" r="16" fill="{c["ac"]}"/>'
    )


def browser(c):
    return _svg(
        f'<circle cx="64" cy="64" r="52" fill="{c["pr"]}"/>'
        f'<ellipse cx="64" cy="64" rx="24" ry="52" fill="none" stroke="{c["pa"]}" stroke-width="7"/>'
        f'<path d="M12 64 h104 M20 38 h88 M20 90 h88" fill="none" stroke="{c["pa"]}" stroke-width="7"/>'
        f'<circle cx="64" cy="64" r="52" fill="none" stroke="{c["prd"]}" stroke-width="7"/>'
    )


def star(c):
    return _svg(
        f'<polygon points="{_star_points(64, 68, 54, 22)}" fill="{c["ac"]}"/>'
        f'<polygon points="{_star_points(64, 68, 36, 15)}" fill="{c["acd"]}"/>'
    )


ICONS = {
    "folder": folder,
    "folder-open": folder_open,
    "document": document,
    "image": image,
    "music": music,
    "video": video,
    "archive": archive,
    "code": code,
    "terminal": terminal,
    "settings": settings,
    "trash": trash,
    "home": home,
    "download": download,
    "mail": mail,
    "browser": browser,
    "star": star,
}
