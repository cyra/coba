#!/usr/bin/env python3
"""Generate the coba themes for iTerm2, VS Code, Micro, OpenCode, Glow and Octarine.

Four schemes, all rooted in Le Corbusier's Polychromie Architecturale (Salubra,
1931 + 1959) and taken further where it did not reach. coba wax is the warm one
and stays closest to the Salubra set. coba pine is a green ground. coba dawn and
coba dusk are a cool slate pair, light and dark, built to invert each other.

Each entry is (hex, id, name). The id is a Salubra number where the tone is one
of the 63, or "*" where it is shaded off them because no member of the set
worked at that contrast.
"""
import json, math, os, plistlib, sys
from pathlib import Path

WAX = {
    #  slot            hex        id       name
    "background":   ("f5f0e8", "*",     "warm ground, on the yellow axis"),
    "foreground":   ("2b3642", "*",     "cool slate ink"),
    "bold":         ("1b232c", "*",     "cool slate ink, deepened"),
    "cursor":       ("c95750", "*",    "red accent"),
    "cursor_text":  ("f5f0e8", "*",     "warm ground, on the yellow axis"),
    "selection":    ("e3dcd0", "*",     "sunken, de-pinked"),
    "selected_text":("2b3642", "*",     "cool slate ink"),
    "link":         ("395a8e", "4320K", "bleu outremer 59"),
    "badge":        ("a33a29", "4320A", "rouge vermillon 59"),
    "tab":          ("ebe4d9", "*",     "panel, de-pinked"),
    "guide":        ("e3dcd0", "*",     "sunken, de-pinked"),
    "comment":      ("65686f", "*",     "cool neutral, darkened to read"),
    "panel":        ("ebe4d9", "*",     "panel, de-pinked"),
    "line":         ("f0eae0", "*",     "panel, lightened and de-pinked"),

    "ansi0":  ("49443b", "32140", "ombre naturelle 31"),
    "ansi1":  ("a33a29", "4320A", "rouge vermillon 59"),
    "ansi2":  ("57633c", "*",     "olive"),
    "ansi3":  ("826417", "*",     "ocre fonce"),
    "ansi4":  ("0e2d58", "4320T", "bleu outremer fonce"),
    "ansi5":  ("6c2b3b", "4320M", "le rubis"),
    "ansi6":  ("2e747f", "*",     "teal, off the blue it collided with"),
    "ansi7":  ("7a7c81", "*",     "cool neutral, darkened to read"),
    "ansi8":  ("65686f", "*",     "cool neutral, darkened to read"),
    "ansi9":  ("b8493a", "*",     "vermillon lightened toward the red accent"),
    "ansi10": ("6e764d", "*",     "olive, lightened"),
    "ansi11": ("a4832a", "*",     "amber-ochre"),
    "ansi12": ("395a8e", "4320K", "bleu outremer 59"),
    "ansi13": ("811c35", "32100", "rouge carmin"),
    "ansi14": ("5a8a93", "32031", "ceruleen vif"),
    "ansi15": ("8d8888", "*",     "cool neutral, darkened to read"),
}

PINE = {
    "background":   ("21302c", "*",     "g0 lifted to L* 18, chroma 7"),
    "foreground":   ("bfd7ce", "*",     "txt, chroma pulled toward the ground"),
    "bold":         ("eafff4", "*",    "hot white"),
    "cursor":       ("8fe6c0", "*",    "mint"),
    "cursor_text":  ("21302c", "*",     "g0 lifted to L* 18, chroma 7"),
    "selection":    ("404f4b", "*",     "surface lifted"),
    "selected_text":("eafff4", "*",    "hot white"),
    "link":         ("8fe6c0", "*",    "mint"),
    "badge":        ("e8a08a", "*",    "err salmon"),
    "tab":          ("101e1b", "*",     "g0 shaded"),
    "guide":        ("404f4b", "*",     "surface lifted"),
    "comment":      ("8ba296", "*",     "txt-dim lifted"),
    "panel":        ("101e1b", "*",     "g0 shaded"),
    "line":         ("2e3d3a", "*",     "surface tint"),

    "ansi0":  ("303f3b", "*",     "surface shaded"),
    "ansi1":  ("e8a08a", "*",    "err salmon"),
    "ansi2":  ("8fe6c0", "*",    "mint"),
    "ansi3":  ("f2b573", "4320L", "ocre jaune clair"),
    "ansi4":  ("7facc6", "4320N", "bleu ceruleen 59"),
    "ansi5":  ("de8da0", "4320C", "rose vif"),
    "ansi6":  ("6db3ad", "*",     "teal, ceruleen moyen shifted off the blue"),
    "ansi7":  ("bfd7ce", "*",     "txt, chroma pulled toward the ground"),
    "ansi8":  ("8ba296", "*",     "txt-dim lifted"),
    "ansi9":  ("f0bcac", "*",     "err salmon lightened"),
    "ansi10": ("d6ffee", "*",    "hot mint"),
    "ansi11": ("f4bd48", "4320W", "le jaune vif"),
    "ansi12": ("96b4c9", "32021", "outremer moyen"),
    "ansi13": ("eba9bb", "*",     "rose vif lightened"),
    "ansi14": ("99bdb8", "32033", "ceruleen clair"),
    "ansi15": ("eafff4", "*",    "hot white"),
}

DUSK = {
    #  slot            hex        id        name
    # This started as a near-black ground under a warm cream, an 81 point L*
    # span at 13.5:1, which glares. The ground is lifted to a L* 19 slate and
    # the ink eased to a 67 point span, where coba pine sits. Everything that
    # was a lift off the near-black is rebuilt upward onto the ground's own
    # hue. The warm-on-cold tension is the point and is kept.
    "background":   ("243037", "*",      "ground lifted to L* 19, slate"),
    "foreground":   ("c1b8b0", "*",      "cream, eased off a 13.5 ratio"),
    "bold":         ("e3ddd7", "*",      "hot cream, eased with the body"),
    "cursor":       ("7bbac7", "*",      "cyan"),
    "cursor_text":  ("243037", "*",      "ground lifted to L* 19, slate"),
    "selection":    ("3d4b54", "*",      "slate lifted to L* 31"),
    "selected_text":("e3ddd7", "*",      "hot cream, eased with the body"),
    "link":         ("7bbac7", "*",      "cyan"),
    "badge":        ("ff5879", "*",      "magenta"),
    "tab":          ("151f25", "*",      "slate shaded to L* 11"),
    "guide":        ("3d4b54", "*",      "slate lifted to L* 31"),
    "comment":      ("9ba5ae", "*",      "slate grey, on the ground's own hue"),
    "panel":        ("151f25", "*",      "slate shaded to L* 11"),
    "line":         ("2e3a41", "*",      "slate lifted one step"),

    "ansi0":  ("303d46", "*",      "shadow slot, slate at L* 25"),
    # This red arrived at 3.6 against its original ground. Lifting it alone slid
    # it into the magenta, so it is rotated 11 degrees toward orange as well.
    "ansi1":  ("e67665", "*",      "red, lifted and rotated off the magenta"),
    "ansi2":  ("7cbf9e", "*",      "green"),
    "ansi3":  ("a4947c", "*",      "yellow, lifted to clear 4.5"),
    # The source ran one hex in both the blue and cyan slots. coba needs them
    # apart, so the cyan keeps it and the blue is pulled off.
    "ansi4":  ("7fa8d8", "*",      "blue, split off the cyan it shared a hex with"),
    "ansi5":  ("ff5c7c", "*",      "magenta, a hair up to clear 4.5"),
    "ansi6":  ("7bbac7", "*",      "cyan"),
    "ansi7":  ("c1b8b0", "*",      "cream, eased off a 13.5 ratio"),
    "ansi8":  ("9ba5ae", "*",      "slate grey, on the ground's own hue"),
    "ansi9":  ("ef5847", "*",      "bright red"),
    "ansi10": ("a2d9b1", "*",      "bright green"),
    "ansi11": ("bbae82", "*",      "bright yellow, off the eased body text"),
    "ansi12": ("a8c4e8", "*",      "blue lightened"),
    "ansi13": ("ff99a1", "*",      "bright magenta"),
    "ansi14": ("dff0eb", "*",      "bright cyan"),
    "ansi15": ("e3ddd7", "*",      "hot cream, eased with the body"),
}

DAWN = {
    #  slot            hex        id   name
    # coba dawn is coba dusk inverted: the same hues, darkened onto a cool
    # ground, so the two work as a light/dark pair. Only the hue family carries
    # over, every tone here is mixed for this ground.
    "background":   ("ebf2f7", "*", "cool ground at L* 95 on the slate axis"),
    "foreground":   ("303e47", "*", "slate ink"),
    "bold":         ("1a242a", "*", "slate ink, deepened"),
    "cursor":       ("00788b", "*", "deep teal accent"),
    "cursor_text":  ("ebf2f7", "*", "cool ground at L* 95 on the slate axis"),
    "selection":    ("ced7dd", "*", "ground sunk to L* 86"),
    "selected_text":("1a242a", "*", "slate ink, deepened"),
    "link":         ("0064a0", "*", "dusk blue, darkened for a light ground"),
    "badge":        ("a93a2f", "*", "dusk red, darkened for a light ground"),
    "tab":          ("dae2e8", "*", "panel at L* 90"),
    "guide":        ("ced7dd", "*", "ground sunk to L* 86"),
    "comment":      ("5f6a72", "*", "slate neutral, darkened to read"),
    "panel":        ("dae2e8", "*", "panel at L* 90"),
    "line":         ("e4eaf0", "*", "panel, lightened"),

    "ansi0":  ("45545f", "*", "slate, near black"),
    "ansi1":  ("a93a2f", "*", "dusk red, darkened"),
    "ansi2":  ("006e47", "*", "dusk green, darkened"),
    "ansi3":  ("795b16", "*", "dusk yellow, darkened"),
    "ansi4":  ("0064a0", "*", "dusk blue, darkened"),
    # On a light ground the red and magenta both darken toward the same
    # crimson, so this one is rotated 24 degrees off the pink dusk uses.
    "ansi5":  ("a2386f", "*", "dusk magenta, darkened and rotated off the red"),
    "ansi6":  ("00697d", "*", "dusk cyan, darkened"),
    "ansi7":  ("738089", "*", "slate neutral"),
    "ansi8":  ("5f6a72", "*", "slate neutral, darkened to read"),
    "ansi9":  ("d35141", "*", "dusk bright red, darkened"),
    "ansi10": ("308c54", "*", "dusk bright green, darkened"),
    "ansi11": ("8c7c24", "*", "dusk bright yellow, darkened"),
    "ansi12": ("0082ca", "*", "dusk bright blue, darkened"),
    "ansi13": ("cc4e89", "*", "dusk bright magenta, darkened and rotated"),
    "ansi14": ("238b77", "*", "dusk bright cyan, darkened"),
    "ansi15": ("808a92", "*", "slate neutral, lightened"),
}

SCHEMES = {"coba wax": WAX, "coba pine": PINE,
           "coba dawn": DAWN, "coba dusk": DUSK}
COBA_GUID = "1A0DEE71-1E00-4B0A-9E51-1B0EC1F0A1DE"
COOL_GUID = "5D05C0DE-2B1B-4D0F-9C21-7E1D0B5A4C33"
HERE = os.path.dirname(os.path.abspath(__file__))


def hx(scheme, slot):
    return scheme[slot][0]


def sharp(scheme, slot):
    return "#" + scheme[slot][0]


# --- contrast -------------------------------------------------------------
def _lin(c):
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(h):
    r, g, b = (_lin(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)))
    return (lb + 0.05) / (la + 0.05)


def delta_e(c1, c2):
    """CIEDE2000. Below about 12 two terminal colours start reading as one."""
    def _lab(x):
        r, g, b = (_lin(int(x[i:i + 2], 16) / 255.0) for i in (0, 2, 4))
        X = (0.4124*r + 0.3576*g + 0.1805*b) / 0.95047
        Y = 0.2126*r + 0.7152*g + 0.0722*b
        Z = (0.0193*r + 0.1192*g + 0.9505*b) / 1.08883
        f = lambda t: t ** (1/3) if t > 0.008856 else 7.787*t + 16/116
        fx, fy, fz = f(X), f(Y), f(Z)
        return 116*fy - 16, 500*(fx - fy), 200*(fy - fz)
    L1, a1, b1 = _lab(c1); L2, a2, b2 = _lab(c2)
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb**7 / (Cb**7 + 25**7))) if Cb else 0
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360
    h2p = math.degrees(math.atan2(b2, a2p)) % 360
    dLp, dCp = L2 - L1, C2p - C1p
    dhp = 0 if C1p * C2p == 0 else ((h2p - h1p + 180) % 360) - 180
    dHp = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dhp) / 2)
    Lb, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    if C1p * C2p == 0:          hbp = h1p + h2p
    elif abs(h1p - h2p) <= 180: hbp = (h1p + h2p) / 2
    elif h1p + h2p < 360:       hbp = (h1p + h2p + 360) / 2
    else:                       hbp = (h1p + h2p - 360) / 2
    T = (1 - 0.17*math.cos(math.radians(hbp - 30)) + 0.24*math.cos(math.radians(2*hbp))
         + 0.32*math.cos(math.radians(3*hbp + 6)) - 0.20*math.cos(math.radians(4*hbp - 63)))
    Sl = 1 + (0.015 * (Lb - 50)**2) / math.sqrt(20 + (Lb - 50)**2)
    Sc, Sh = 1 + 0.045 * Cbp, 1 + 0.015 * Cbp * T
    Rt = (-2 * math.sqrt(Cbp**7 / (Cbp**7 + 25**7))
          * math.sin(math.radians(60 * math.exp(-(((hbp - 275) / 25) ** 2))))) if Cbp else 0
    return math.sqrt((dLp/Sl)**2 + (dCp/Sc)**2 + (dHp/Sh)**2 + Rt * (dCp/Sc) * (dHp/Sh))


# One source of truth for the gate. check() enforces these and build_contrast()
# publishes them; writing the numbers twice would let the table drift from what
# is actually enforced.
#
# ansi0 is the shadow slot, meant to sit near the ground, so it has no floor.
# Everything else, 7 and 15 included, is a colour programs emit as text.
FLOORS = ([("foreground", 4.5), ("comment", 4.5)]
          + [(f"ansi{i}", 4.5) for i in range(1, 7)]
          + [(f"ansi{i}", 3.0) for i in (7, 8, 9, 10, 11, 12, 13, 14, 15)])

# Body text and comments must not read as one of the colours they sit next to.
# Looser for the brights: a pale ink near a pale bright is normal in a
# near-monochrome scheme, a comment the same colour as a string is not.
INK_DE = [(i, 10.0) for i in range(1, 7)] + [(i, 7.5) for i in (9, 10, 11, 12, 13, 14)]

# Slots carrying different meanings. Same-hue normal/bright pairs are skipped:
# looking alike is the point of a bright.
PAIRS, PAIR_DE = ((1, 3), (1, 5), (2, 3), (2, 6), (4, 6), (6, 12), (1, 13), (2, 14)), 12.0


def measure(s):
    """Every gated number for one scheme, as (label, value, floor) triples."""
    bg = hx(s, "background")
    out = [(slot, contrast(hx(s, slot), bg), floor) for slot, floor in FLOORS]
    out += [(f"{base}/ansi{i}", delta_e(hx(s, base), hx(s, f"ansi{i}")), floor)
            for base in ("foreground", "comment") for i, floor in INK_DE]
    out += [(f"ansi{i}/ansi{j}", delta_e(hx(s, f"ansi{i}"), hx(s, f"ansi{j}")), PAIR_DE)
            for i, j in PAIRS]
    return out


def check(strict=False):
    """Contrast floors, plus the pairs that must not read as one colour."""
    bad = []
    for name, s in SCHEMES.items():
        for label, value, floor in measure(s):
            if value < floor:
                bad.append(f"{name} {label} {value:.2f} < {floor}")
    for line in bad:
        print("CONTRAST:", line, file=sys.stderr)
    if strict and bad:
        sys.exit(1)
    return not bad


# --- iTerm2 ---------------------------------------------------------------
ITERM_SLOTS = {
    "Background": "background", "Foreground": "foreground", "Bold": "bold",
    "Link": "link", "Cursor": "cursor", "Cursor Text": "cursor_text",
    "Selection": "selection", "Selected Text": "selected_text",
    "Badge": "badge", "Tab": "tab", "Cursor Guide": "guide",
    **{f"Ansi {i}": f"ansi{i}" for i in range(16)},
}


def comp(h, alpha=True):
    d = {"Color Space": "sRGB"}
    for k, i in (("Red Component", 0), ("Green Component", 2), ("Blue Component", 4)):
        d[k] = int(h[i:i + 2], 16) / 255.0
    if alpha:
        d["Alpha Component"] = 1.0
    return d


# Everything both profiles share. Colours and the light/dark split are not here.
# No font: it inherits whatever Default already has.
PROFILE_BASE = {
    "Dynamic Profile Parent Name": "Default",
    "Use Non-ASCII Font": False,
    "ASCII Anti Aliased": True,
    "Non-ASCII Anti Aliased": True,
    "Horizontal Spacing": 1.0,
    "Vertical Spacing": 1.0,
    "Use Bold Font": True,
    "Use Bright Bold": False,
    "Minimum Contrast": 0,
    "Show Mark Indicators": False,
}


def build_iterm():
    out = os.path.join(HERE, "iterm")
    os.makedirs(out, exist_ok=True)
    for fname, s in (("coba-wax", WAX), ("coba-pine", PINE),
                     ("coba-dawn", DAWN), ("coba-dusk", DUSK)):
        with open(os.path.join(out, fname + ".itermcolors"), "wb") as f:
            plistlib.dump({f"{k} Color": comp(hx(s, v)) for k, v in ITERM_SLOTS.items()}, f)

    profiles = [{
        # The switching profile: light by day, pine by night.
        "Name": "coba",
        "Guid": COBA_GUID,
        **PROFILE_BASE,
        "Use Separate Colors for Light and Dark Mode": True,
        **{f"{k} Color (Light)": comp(hx(WAX, v), alpha=False) for k, v in ITERM_SLOTS.items()},
        **{f"{k} Color (Dark)": comp(hx(PINE, v), alpha=False) for k, v in ITERM_SLOTS.items()},
    }, {
        # The cool pair: dawn by day, dusk by night. Same hue family either way.
        "Name": "coba cool",
        "Guid": COOL_GUID,
        **PROFILE_BASE,
        "Use Separate Colors for Light and Dark Mode": True,
        **{f"{k} Color (Light)": comp(hx(DAWN, v), alpha=False) for k, v in ITERM_SLOTS.items()},
        **{f"{k} Color (Dark)": comp(hx(DUSK, v), alpha=False) for k, v in ITERM_SLOTS.items()},
    }]
    with open(os.path.join(out, "coba.json"), "w") as f:
        json.dump({"Profiles": profiles}, f, indent=2)
        f.write("\n")


# --- VS Code --------------------------------------------------------------
def vscode_theme(name, s, kind):
    g, a = (lambda k: sharp(s, k)), (lambda i: sharp(s, f"ansi{i}"))
    bg, fg, panel, line = g("background"), g("foreground"), g("panel"), g("line")
    accent, muted = g("cursor"), g("comment")
    return {
        "name": name,
        "type": kind,
        "semanticHighlighting": True,
        "colors": {
            "editor.background": bg,
            "editor.foreground": fg,
            "editor.lineHighlightBackground": line,
            "editor.selectionBackground": g("selection"),
            "editor.selectionHighlightBackground": g("guide"),
            "editor.findMatchBackground": g("guide"),
            "editor.findMatchHighlightBackground": line,
            "editorCursor.foreground": g("cursor"),
            "editorLineNumber.foreground": a(8),
            "editorLineNumber.activeForeground": fg,
            "editorIndentGuide.background1": line,
            "editorIndentGuide.activeBackground1": a(8),
            "editorWhitespace.foreground": line,
            "editorBracketMatch.background": g("selection"),
            "editorBracketMatch.border": accent,
            "editorGutter.addedBackground": a(2),
            "editorGutter.modifiedBackground": a(4),
            "editorGutter.deletedBackground": a(1),
            "editorError.foreground": a(1),
            "editorWarning.foreground": a(3),
            "editorInfo.foreground": a(4),
            "editorWidget.background": panel,
            "editorWidget.border": line,
            "editorSuggestWidget.selectedBackground": g("selection"),
            "editorHoverWidget.background": panel,
            "editorHoverWidget.border": line,
            "sideBar.background": panel,
            "sideBar.foreground": fg,
            "sideBar.border": line,
            "sideBarSectionHeader.background": panel,
            "sideBarTitle.foreground": muted,
            "activityBar.background": panel,
            "activityBar.foreground": fg,
            "activityBar.inactiveForeground": muted,
            "activityBar.border": line,
            "activityBarBadge.background": accent,
            "activityBarBadge.foreground": g("cursor_text"),
            "statusBar.background": panel,
            "statusBar.foreground": muted,
            "statusBar.border": line,
            "statusBar.noFolderBackground": panel,
            "statusBar.debuggingBackground": accent,
            "statusBar.debuggingForeground": g("cursor_text"),
            "statusBarItem.remoteBackground": a(4),
            "statusBarItem.remoteForeground": g("background"),
            "titleBar.activeBackground": panel,
            "titleBar.activeForeground": fg,
            "titleBar.inactiveBackground": panel,
            "titleBar.inactiveForeground": muted,
            "titleBar.border": line,
            "tab.activeBackground": bg,
            "tab.activeForeground": fg,
            "tab.activeBorderTop": accent,
            "tab.inactiveBackground": panel,
            "tab.inactiveForeground": muted,
            "tab.border": line,
            "editorGroupHeader.tabsBackground": panel,
            "editorGroupHeader.tabsBorder": line,
            "breadcrumb.background": bg,
            "breadcrumb.foreground": muted,
            "breadcrumb.focusForeground": fg,
            "panel.background": bg,
            "panel.border": line,
            "panelTitle.activeForeground": fg,
            "panelTitle.inactiveForeground": muted,
            "terminal.background": bg,
            "terminal.foreground": fg,
            "terminalCursor.foreground": g("cursor"),
            "terminal.selectionBackground": g("selection"),
            **{f"terminal.ansi{k}": a(i) for k, i in (
                ("Black", 0), ("Red", 1), ("Green", 2), ("Yellow", 3),
                ("Blue", 4), ("Magenta", 5), ("Cyan", 6), ("White", 7),
                ("BrightBlack", 8), ("BrightRed", 9), ("BrightGreen", 10),
                ("BrightYellow", 11), ("BrightBlue", 12), ("BrightMagenta", 13),
                ("BrightCyan", 14), ("BrightWhite", 15))},
            "list.activeSelectionBackground": g("selection"),
            "list.activeSelectionForeground": fg,
            "list.inactiveSelectionBackground": line,
            "list.hoverBackground": line,
            "list.highlightForeground": accent,
            "input.background": bg,
            "input.foreground": fg,
            "input.border": line,
            "inputOption.activeBorder": accent,
            "dropdown.background": panel,
            "dropdown.border": line,
            "button.background": accent,
            "button.foreground": g("cursor_text"),
            "badge.background": g("badge"),
            "badge.foreground": g("background"),
            "focusBorder": accent,
            "foreground": fg,
            "widget.shadow": "#00000022",
            "scrollbarSlider.background": g("selection") + "99",
            "scrollbarSlider.hoverBackground": g("selection"),
            "scrollbarSlider.activeBackground": a(8),
            "minimap.selectionHighlight": g("selection"),
            "gitDecoration.modifiedResourceForeground": a(4),
            "gitDecoration.addedResourceForeground": a(2),
            "gitDecoration.deletedResourceForeground": a(1),
            "gitDecoration.untrackedResourceForeground": a(2),
            "gitDecoration.ignoredResourceForeground": muted,
            "textLink.foreground": g("link"),
            "textLink.activeForeground": accent,
            "peekViewEditor.background": panel,
            "peekViewResult.background": panel,
            "notificationCenterHeader.background": panel,
            "notifications.background": panel,
            "notifications.border": line,
        },
        "tokenColors": [
            {"scope": ["comment", "punctuation.definition.comment"],
             "settings": {"foreground": muted, "fontStyle": "italic"}},
            {"scope": ["string", "constant.other.symbol", "meta.embedded.assembly"],
             "settings": {"foreground": a(2)}},
            {"scope": ["constant.numeric", "constant.language", "constant.character",
                       "keyword.other.unit"],
             "settings": {"foreground": a(5)}},
            {"scope": ["keyword", "storage", "storage.type", "keyword.control"],
             "settings": {"foreground": a(1)}},
            {"scope": ["keyword.operator", "punctuation.separator", "punctuation.terminator"],
             "settings": {"foreground": a(8) if kind == "light" else a(7)}},
            {"scope": ["entity.name.function", "support.function", "meta.function-call"],
             "settings": {"foreground": a(4)}},
            {"scope": ["entity.name.type", "entity.name.class", "support.type",
                       "support.class", "entity.other.inherited-class"],
             "settings": {"foreground": a(6)}},
            {"scope": ["variable", "variable.other", "meta.definition.variable"],
             "settings": {"foreground": fg}},
            {"scope": ["variable.parameter", "variable.other.property",
                       "support.variable.property"],
             "settings": {"foreground": a(12)}},
            {"scope": ["entity.name.tag", "punctuation.definition.tag"],
             "settings": {"foreground": a(1)}},
            {"scope": ["entity.other.attribute-name"],
             "settings": {"foreground": a(3), "fontStyle": "italic"}},
            {"scope": ["support.type.property-name.json", "support.type.property-name.css",
                       "meta.object-literal.key"],
             "settings": {"foreground": a(4)}},
            {"scope": ["markup.heading", "entity.name.section"],
             "settings": {"foreground": a(1), "fontStyle": "bold"}},
            {"scope": ["markup.bold"], "settings": {"fontStyle": "bold"}},
            {"scope": ["markup.italic"], "settings": {"fontStyle": "italic"}},
            {"scope": ["markup.inline.raw", "markup.fenced_code"],
             "settings": {"foreground": a(3)}},
            {"scope": ["markup.underline.link"],
             "settings": {"foreground": g("link"), "fontStyle": "underline"}},
            {"scope": ["markup.inserted"], "settings": {"foreground": a(2)}},
            {"scope": ["markup.deleted"], "settings": {"foreground": a(1)}},
            {"scope": ["markup.changed"], "settings": {"foreground": a(3)}},
            {"scope": ["invalid", "invalid.illegal"], "settings": {"foreground": a(9)}},
        ],
    }


def build_vscode():
    out = os.path.join(HERE, "vscode", "themes")
    os.makedirs(out, exist_ok=True)
    for slug, label, s, kind in (("coba-wax", "coba wax", WAX, "light"),
                                 ("coba-pine", "coba pine", PINE, "dark"),
                                 ("coba-dawn", "coba dawn", DAWN, "light"),
                                 ("coba-dusk", "coba dusk", DUSK, "dark")):
        with open(os.path.join(out, f"{slug}-color-theme.json"), "w") as f:
            json.dump(vscode_theme(label, s, kind), f, indent=2)
            f.write("\n")


# --- Micro ------------------------------------------------------------------
MICRO_TERMINAL_THEME = """\
color-link comment "brightblack"
color-link constant "brightcyan"
color-link identifier "brightmagenta"
color-link statement "brightyellow"
color-link preproc "magenta"
color-link type "green"
color-link special "cyan"
color-link ignore "default"
color-link error "brightred"
color-link todo "brightred"
color-link indent-char "brightblack"
color-link line-number "brightblack"
color-link current-line-number "default"
color-link selection "default"
color-link cursor-line "default"
color-link divider "cyan,default"
color-link scrollbar "brightblack"
color-link message "default"
color-link statusline.suggestions "default"
color-link diff-added "green"
color-link diff-modified "blue"
color-link diff-deleted "red"
color-link gutter-error "brightred"
color-link gutter-warning "yellow"
color-link statusline "default"
color-link statusline.inactive "default"
color-link tabbar "default"
"""


MICRO_SLOTS = {
    "default": "foreground",
    "comment": "comment",
    "identifier": "foreground",
    "constant": "ansi5",
    "constant.string": "ansi2",
    "constant.string.char": "ansi6",
    "statement": "ansi1",
    "symbol.operator": "comment",
    "preproc": "ansi3",
    "type": "ansi4",
    "special": "ansi6",
    "underlined": "link",
    "error": "ansi9",
    "todo": "ansi11",
    "hlsearch": "ansi11",
    "statusline": "foreground",
    "tabbar": "foreground",
    "indent-char": "line",
    "line-number": "comment",
    "current-line-number": "foreground",
    "diff-added": "ansi2",
    "diff-modified": "ansi4",
    "diff-deleted": "ansi1",
    "gutter-error": "ansi1",
    "gutter-warning": "ansi3",
    "cursor-line": "line",
    "color-column": "line",
    "match-brace": "cursor",
    "tab-error": "ansi1",
    "trailingws": "ansi1",
}


def micro_theme(s):
    bg = sharp(s, "background")
    lines = []
    for group, slot in MICRO_SLOTS.items():
        fg = sharp(s, slot)
        if group in {"diff-added", "diff-modified", "diff-deleted", "cursor-line", "color-column",
                     "tab-error", "trailingws"}:
            lines.append(f'color-link {group} "{fg}"')
        elif group == "hlsearch":
            lines.append(f'color-link {group} "{bg},{fg}"')
        elif group == "match-brace":
            lines.append(f'color-link {group} "{bg},{fg}"')
        else:
            lines.append(f'color-link {group} "{fg},{bg}"')
    lines.append(f'color-link error "bold {sharp(s, "ansi9")},{bg}"')
    lines.append(f'color-link todo "bold {sharp(s, "ansi11")},{bg}"')
    lines.append(f'color-link type.extended "default"')
    return "\n".join(lines) + "\n"


def build_micro():
    out = os.path.join(HERE, "micro", "colorschemes")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "coba.micro"), "w") as f:
        f.write(MICRO_TERMINAL_THEME)
    for slug, name in (("coba-wax", "coba wax"), ("coba-pine", "coba pine"),
                       ("coba-dawn", "coba dawn"), ("coba-dusk", "coba dusk")):
        with open(os.path.join(out, slug + ".micro"), "w") as f:
            f.write(micro_theme(SCHEMES[name]))


# --- OpenCode -------------------------------------------------------------
# OpenCode themes carry both modes in one file. Keep the same two pairings as
# the iTerm dynamic profiles: wax/pine for coba and dawn/dusk for coba-cool.
OPENCODE_SLOTS = {
    "primary": "cursor",
    "secondary": "ansi5",
    "accent": "ansi6",
    "error": "ansi1",
    "warning": "ansi3",
    "success": "ansi2",
    "info": "ansi4",
    "text": "foreground",
    "textMuted": "comment",
    "selectedListItemText": "cursor_text",
    "background": "background",
    "backgroundPanel": "panel",
    "backgroundElement": "line",
    "backgroundMenu": "panel",
    "border": "guide",
    "borderActive": "cursor",
    "borderSubtle": "line",
    "diffAdded": "ansi2",
    "diffRemoved": "ansi1",
    "diffContext": "comment",
    "diffHunkHeader": "ansi4",
    "diffHighlightAdded": "ansi10",
    "diffHighlightRemoved": "ansi9",
    "diffLineNumber": "comment",
    "markdownText": "foreground",
    "markdownHeading": "ansi4",
    "markdownLink": "link",
    "markdownLinkText": "cursor",
    "markdownCode": "ansi2",
    "markdownBlockQuote": "comment",
    "markdownEmph": "ansi3",
    "markdownStrong": "bold",
    "markdownHorizontalRule": "guide",
    "markdownListItem": "ansi4",
    "markdownListEnumeration": "cursor",
    "markdownImage": "link",
    "markdownImageText": "cursor",
    "markdownCodeBlock": "foreground",
    "syntaxComment": "comment",
    "syntaxKeyword": "ansi1",
    "syntaxFunction": "ansi4",
    "syntaxVariable": "foreground",
    "syntaxString": "ansi2",
    "syntaxNumber": "ansi5",
    "syntaxType": "ansi6",
    "syntaxOperator": "comment",
    "syntaxPunctuation": "foreground",
}


def opencode_theme(light_name, dark_name):
    light, dark = SCHEMES[light_name], SCHEMES[dark_name]
    light_prefix, dark_prefix = light_name.split()[-1], dark_name.split()[-1]

    def ref(prefix, slot):
        return prefix + "".join(part.title() for part in slot.split("_"))

    defs = {}
    for prefix, scheme in ((light_prefix, light), (dark_prefix, dark)):
        defs.update({ref(prefix, slot): sharp(scheme, slot) for slot in scheme})

    def variant(slot):
        return {"dark": ref(dark_prefix, slot), "light": ref(light_prefix, slot)}

    theme = {name: variant(slot) for name, slot in OPENCODE_SLOTS.items()}

    # Diff grounds need a tint, not a full-strength syntax colour. Dark modes
    # can carry slightly more chroma before the code loses contrast.
    for mode, prefix, scheme, amount in (
        ("dark", dark_prefix, dark, 0.18),
        ("light", light_prefix, light, 0.12),
    ):
        bg = hx(scheme, "background")
        for change, slot in (("Added", "ansi2"), ("Removed", "ansi1")):
            diff = f"{prefix}Diff{change}Bg"
            line = f"{prefix}Diff{change}LineNumberBg"
            defs[diff] = "#" + mix(bg, hx(scheme, slot), amount)
            defs[line] = "#" + mix(bg, hx(scheme, slot), amount + 0.06)
            theme.setdefault(f"diff{change}Bg", {})[mode] = diff
            theme.setdefault(f"diff{change}LineNumberBg", {})[mode] = line

    theme["diffContextBg"] = variant("line")
    return {"$schema": "https://opencode.ai/theme.json", "defs": defs, "theme": theme}


def build_opencode():
    out = os.path.join(HERE, "opencode")
    os.makedirs(out, exist_ok=True)
    for filename, light, dark in (
        ("coba.json", "coba wax", "coba pine"),
        ("coba-cool.json", "coba dawn", "coba dusk"),
    ):
        with open(os.path.join(out, filename), "w") as f:
            json.dump(opencode_theme(light, dark), f, indent=2)
            f.write("\n")


# --- Pi -------------------------------------------------------------------
def pi_theme(name, s, appearance):
    """Build a Pi coding-agent theme from one Coba scheme."""
    bg = hx(s, "background")
    tint = 0.12 if appearance == "light" else 0.18
    vars = {
        slot: sharp(s, slot) for slot in (
            "background", "foreground", "bold", "cursor", "selection", "link",
            "guide", "comment", "panel", "line",
            "ansi1", "ansi2", "ansi3", "ansi4", "ansi5", "ansi6", "ansi8",
            "ansi9", "ansi10", "ansi11", "ansi12", "ansi13", "ansi14",
        )
    }
    vars.update({
        "error": sharp(s, "ansi1"),
        "mark": sharp(s, "ansi11"),
        "searchBg": "#" + mix(bg, hx(s, "ansi11"), tint + 0.08),
        "customBg": "#" + mix(bg, hx(s, "ansi5"), tint),
        "toolSuccessBg": "#" + mix(bg, hx(s, "ansi2"), tint),
        "toolErrorBg": "#" + mix(bg, hx(s, "ansi1"), tint),
        "toolOutputInk": "#" + mix(
            hx(s, "comment"), hx(s, "foreground"), 0.20 if appearance == "light" else 0.80
        ),
    })
    colors = {
        "accent": "cursor",
        "border": "comment",
        "borderAccent": "cursor",
        "borderMuted": "guide",
        "success": "ansi2",
        "error": "error",
        "warning": "ansi3",
        "muted": "comment",
        "dim": "comment",
        "text": "foreground",
        "thinkingText": "comment",
        "scrollbarTrack": "line",
        "scrollbarThumb": "comment",
        "selectedBg": "selection",
        "searchMatchBg": "searchBg",
        "searchMatchText": "foreground",
        "userMessageBg": "panel",
        "userMessageText": "foreground",
        "customMessageBg": "customBg",
        "customMessageText": "foreground",
        "customMessageLabel": "ansi5",
        "toolPendingBg": "panel",
        "toolSuccessBg": "toolSuccessBg",
        "toolErrorBg": "toolErrorBg",
        "toolTitle": "foreground",
        "toolOutput": "toolOutputInk",
        "mdHeading": "ansi4",
        "mdLink": "link",
        "mdLinkUrl": "comment",
        "mdCode": "ansi2",
        "mdCodeBlock": "foreground",
        "mdCodeBlockBorder": "comment",
        "mdQuote": "comment",
        "mdQuoteBorder": "guide",
        "mdHr": "guide",
        "mdListBullet": "ansi4",
        "toolDiffAdded": "ansi2",
        "toolDiffRemoved": "ansi1",
        "toolDiffContext": "comment",
        "syntaxComment": "comment",
        "syntaxKeyword": "ansi1",
        "syntaxFunction": "ansi4",
        "syntaxVariable": "foreground",
        "syntaxString": "ansi2",
        "syntaxNumber": "ansi5",
        "syntaxType": "ansi6",
        "syntaxOperator": "comment",
        "syntaxPunctuation": "foreground",
        "thinkingOff": "comment",
        "thinkingMinimal": "ansi8",
        "thinkingLow": "ansi4",
        "thinkingMedium": "ansi6",
        "thinkingHigh": "ansi5",
        "thinkingXhigh": "ansi13",
        "thinkingMax": "ansi9",
        "bashMode": "ansi2",
    }
    return {
        "$schema": "https://pi.dev/schemas/theme.schema.json",
        "name": name,
        "appearance": appearance,
        "vars": vars,
        "colors": colors,
        "export": {"pageBg": "background", "cardBg": "panel", "infoBg": "searchBg"},
    }


def build_pi():
    out = os.path.join(HERE, "pi")
    os.makedirs(out, exist_ok=True)
    for slug, name, appearance in (
        ("coba-wax", "coba wax", "light"),
        ("coba-pine", "coba pine", "dark"),
        ("coba-dawn", "coba dawn", "light"),
        ("coba-dusk", "coba dusk", "dark"),
    ):
        with open(os.path.join(out, slug + ".json"), "w") as f:
            json.dump(pi_theme(slug, SCHEMES[name], appearance), f, indent=2)
            f.write("\n")


# --- Glow -----------------------------------------------------------------
def glow_theme(s):
    def color(slot, **style):
        return {"color": sharp(s, slot), **style}

    bg = sharp(s, "background")
    chroma_slots = {
        "error": "ansi1",
        "comment": "comment",
        "comment_preproc": "ansi3",
        "keyword": "ansi1",
        "keyword_type": "ansi4",
        "operator": "foreground",
        "name_builtin": "ansi6",
        "name_class": "ansi4",
        "name_constant": "ansi5",
        "name_function": "ansi4",
        "literal_number": "ansi5",
        "literal_string": "ansi2",
        "literal_string_escape": "ansi6",
        "generic_deleted": "ansi1",
        "generic_inserted": "ansi2",
        "generic_subheading": "ansi4",
    }
    return {
        "document": color("foreground", background_color=bg, margin=2,
                          block_prefix="\n", block_suffix="\n"),
        "heading": color("ansi4", bold=True, block_suffix="\n"),
        "h1": color("bold", prefix="# "),
        **{f"h{level}": {"prefix": "#" * level + " "} for level in range(2, 7)},
        "block_quote": color("comment", indent=1, indent_token="│ "),
        "list": {"level_indent": 2},
        "item": {"block_prefix": "• "},
        "enumeration": {"block_prefix": ". "},
        "task": {"ticked": "[x] ", "unticked": "[ ] "},
        "emph": {"italic": True},
        "strong": color("bold", bold=True),
        "strikethrough": {"crossed_out": True},
        "hr": color("comment", format="\n────────\n"),
        "link": color("link", underline=True),
        "link_text": color("link", bold=True),
        "image": color("link", underline=True),
        "image_text": color("comment", format="Image: {{.text}} →"),
        "code": color("ansi5", background_color=sharp(s, "panel"),
                      prefix="\u00a0", suffix="\u00a0"),
        "code_block": color("foreground", margin=2, chroma={
            # Chroma's terminal formatter drops the theme-wide background.
            "text": color("foreground", background_color=bg),
            **{token: color(slot) for token, slot in chroma_slots.items()},
        }),
        "table": color("foreground", background_color=bg),
        "definition_description": {"block_prefix": "\n• "},
    }


def build_glow():
    out = os.path.join(HERE, "glow")
    os.makedirs(out, exist_ok=True)
    for name, scheme in SCHEMES.items():
        filename = name.replace(" ", "-") + ".json"
        with open(os.path.join(out, filename), "w", encoding="utf-8") as f:
            json.dump(glow_theme(scheme), f, indent=2, ensure_ascii=False)
            f.write("\n")


def build_preview(name, s, path):
    """One SVG per scheme: a terminal specimen over the 16 slots.

    A bare colour strip shows the palette but not the theme. This renders real
    output in it, which is what the README is for. Only the first tspan of each
    line is positioned; the rest flow, so nothing depends on guessing the glyph
    advance of whichever monospace font the renderer happens to resolve. No
    window chrome: coba is a colour scheme, not a window, so the specimen is
    just the background and padding, the same shape it takes over a real
    terminal's own content area.
    """
    g, a = (lambda k: sharp(s, k)), (lambda i: sharp(s, f"ansi{i}"))
    FS, LH, W, PAD = 13, 21, 720, 18
    TOP = PAD + FS

    def line(y, segs):
        out = []
        for i, (text, fill) in enumerate(segs):
            esc = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            pos = f' x="{PAD}" y="{y}"' if i == 0 else ""
            out.append(f'<tspan{pos} fill="{fill}">{esc}</tspan>')
        return "".join(out)

    fg, dim = g("foreground"), g("comment")
    rows = [
        [("~/dev/coba", dim)],
        [("base ", dim), ("\u276f ", a(5)), ("python3", a(2)), (" build.py ", fg), ("--strict", a(6))],
        [("built iterm/, vscode/, octarine/ ", fg), ("(contrast ok)", dim)],
        [("base ", dim), ("\u276f ", a(5)), ("git", a(2)), (" status ", fg), ("--short", a(6))],
        [(" M", a(3)), (" build.py", fg)],
        [("??", a(2)), (" octarine/", fg)],
        [("base ", dim), ("\u276f ", a(5)), ("\u2588", g("cursor"))],
    ]
    body_h = TOP + LH * len(rows) + 10
    sw_y, SW = body_h + 6, 26
    H = sw_y + SW + PAD

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'viewBox="0 0 {W} {H}" role="img" aria-label="{name} colour scheme preview">',
             f'<rect width="{W}" height="{H}" rx="6" fill="{g("background")}"/>']
    parts.append(f'<text font-size="{FS}" xml:space="preserve" '
                 f'font-family="ui-monospace,SFMono-Regular,Menlo,monospace">')
    for i, segs in enumerate(rows):
        parts.append(line(TOP + i * LH, segs))
    parts.append("</text>")
    cw = (W - PAD * 2) / 16
    for i in range(16):
        parts.append(f'<rect x="{PAD + i * cw:.1f}" y="{sw_y}" width="{cw - 3:.1f}" '
                     f'height="{SW}" rx="2" fill="{a(i)}"/>')
    parts.append("</svg>")
    with open(path, "w") as f:
        f.write("\n".join(parts) + "\n")


def build_previews():
    out = os.path.join(HERE, "assets")
    os.makedirs(out, exist_ok=True)
    for slug, name in (("coba-wax", "coba wax"), ("coba-pine", "coba pine"),
                       ("coba-dawn", "coba dawn"), ("coba-dusk", "coba dusk")):
        build_preview(name, SCHEMES[name], os.path.join(out, slug + ".svg"))


# --- Octarine -------------------------------------------------------------
# Octarine themes are a flat block of CSS custom properties, imported through
# Settings > Theme Creator. Missing variables are filled from the base theme,
# so every variable it reads is set here rather than left to inherit.
#
# The surface ladder differs by scheme: coba wax stacks upward off the ground
# (panel is lighter), coba pine stacks the sidebar darker than the ground and
# lifts the inline surfaces instead. So the ladder is per-scheme, not a formula.
LADDER = {
    "coba wax": ("line", "panel", "selection"),
    "coba pine":  ("line", "ansi0", "selection"),
    "coba dusk":  ("line", "ansi0", "selection"),
    "coba dawn":  ("line", "panel", "selection"),
}


def mix(a, b, t):
    """Blend two hexes in sRGB. Used for the tints Octarine wants where the
    palette has no slot: mark, error ground, hover. Opaque on purpose, an
    alpha would sit differently over the sidebar than over the editor."""
    return "".join(f"{round(int(a[i:i+2],16)*(1-t) + int(b[i:i+2],16)*t):02x}"
                   for i in (0, 2, 4))


def octarine_vars(name, s):
    g, a = (lambda k: sharp(s, k)), (lambda i: sharp(s, f"ansi{i}"))
    bg = hx(s, "background")
    inter, second, third = (sharp(s, k) for k in LADDER[name])
    return {
        "--color-text-primary":     g("foreground"),
        "--color-text-secondary":   g("comment"),
        # A real ladder: comment, then two steps sunk toward the ground. ansi8
        # is not used here, it is the same hex as comment in coba pine.
        "--color-text-tertiary":    "#" + mix(bg, hx(s, "comment"), 0.80),
        "--color-text-placeholder": "#" + mix(bg, hx(s, "comment"), 0.55),
        "--color-text-link":        g("link"),
        "--color-text-accent":      g("cursor"),
        "--color-text-error":       a(1),
        "--color-editor-body":      g("foreground"),
        "--color-editor-heading":   g("bold"),

        "--color-bg-primary":      g("background"),
        "--color-bg-intermediate": inter,
        "--color-bg-secondary":    second,
        "--color-bg-tertiary":     third,
        "--color-bg-hover":        inter,
        "--color-bg-accent":       g("cursor"),
        "--color-bg-doc-link":     "#" + mix(bg, hx(s, "link"), 0.22),
        "--color-bg-mark":         "#" + mix(bg, hx(s, "ansi11"), 0.30),
        "--color-bg-error":        "#" + mix(bg, hx(s, "ansi1"), 0.22),
        "--color-bg-kbd":          second,
        "--color-bg-tooltip":      g("tab"),
        "--color-app-sidebar":     g("panel"),

        "--color-border-primary":   g("guide"),
        "--color-border-secondary": inter,
        "--color-border-accent":    g("cursor"),
        "--color-border-error":     a(1),
        "--color-icon":             g("comment"),
        "--color-outline-primary":  g("cursor"),
    }


# Fixed so a rebuild does not churn the file. Octarine only displays these.
OCTARINE_STAMP = 1755950000000

# Octarine forks a custom theme off a built-in and keeps the parent recorded.
# It never reads back through it: all 27 variables are set, and the app has no
# :root fallback, so nothing here actually inherits.
OCTARINE_BASE = {"coba wax": "default-light", "coba pine": "default-dark",
                 "coba dawn": "default-light", "coba dusk": "default-dark"}


def build_octarine():
    out = os.path.join(HERE, "octarine")
    os.makedirs(out, exist_ok=True)
    themes = []
    for slug, name in (("coba-wax", "coba wax"), ("coba-pine", "coba pine"),
                       ("coba-dawn", "coba dawn"), ("coba-dusk", "coba dusk")):
        v = octarine_vars(name, SCHEMES[name])
        # Comments are rejected by the Theme Creator's paste import, so the
        # file is variable lines only.
        body = "\n".join(f"{k}: {val};" for k, val in v.items()) + "\n"
        with open(os.path.join(out, slug + ".css"), "w") as f:
            f.write(body)
        themes.append({
            "id": slug,
            "name": name,
            "variables": v,
            "dark": OCTARINE_BASE[name] == "default-dark",
            "baseTheme": OCTARINE_BASE[name],
            "created": OCTARINE_STAMP,
            "modified": OCTARINE_STAMP,
        })
    # Drops into <workspace>/.octarine/themes.json. install-octarine.sh merges
    # it rather than copying, so themes made in the app are not lost.
    with open(os.path.join(out, "themes.json"), "w") as f:
        json.dump(themes, f, indent=2)
        f.write("\n")


def build_contrast():
    """CONTRAST.md: every number the gate checks, with its margin.

    The gate says pass or fail. This publishes the actual figures, which is the
    part worth reading: where a scheme sits comfortably and where it is a
    rounding error from the floor.
    """
    lines = ["# Contrast", "",
             "Generated by `build.py`. Every figure is measured from",
             "`palette.json`, not asserted. `python3 build.py --strict` refuses to",
             "write if any of them falls below its floor.", "",
             "Ratios are WCAG 2.x contrast against the scheme's own ground.",
             "Separations are CIEDE2000, which is roughly perceptual: below about",
             "12, two terminal colours start reading as one.", ""]

    tight = []
    for name, s in SCHEMES.items():
        rows = measure(s)
        worst = min(rows, key=lambda r: r[1] - r[2])
        tight.append((worst[1] - worst[2], name, worst))
        ratios = [r for r in rows if "/" not in r[0]]
        seps = [r for r in rows if "/" in r[0]]

        lines += [f"## {name}", "",
                  f"Ground `{sharp(s, 'background')}`, ink `{sharp(s, 'foreground')}`.", "",
                  "| slot | hex | ratio | floor | margin |",
                  "| --- | --- | --: | --: | --: |"]
        for slot, val, floor in ratios:
            lines.append(f"| {slot} | `{sharp(s, slot)}` | {val:.2f} | {floor} | "
                         f"{val - floor:+.2f} |")
        lines += ["", "| separation | dE | floor | margin |", "| --- | --: | --: | --: |"]
        for label, val, floor in seps:
            lines.append(f"| {label} | {val:.1f} | {floor} | {val - floor:+.1f} |")
        lines += ["", f"`ansi0` (`{sharp(s, 'ansi0')}`) is the shadow slot and has no "
                      f"floor; it is meant to sit near the ground.", ""]

    tight.sort()
    lines += ["## Tightest margins", "",
              "The closest call in each scheme. These are what to watch when",
              "editing a palette.", "",
              "| scheme | measure | value | floor | margin |",
              "| --- | --- | --: | --: | --: |"]
    for margin, name, (label, val, floor) in tight:
        lines.append(f"| {name} | {label} | {val:.2f} | {floor} | {margin:+.2f} |")
    lines.append("")

    with open(os.path.join(HERE, "CONTRAST.md"), "w") as f:
        f.write("\n".join(lines))


# --- Velocity --------------------------------------------------------------

VELOCITY_PAINTS = {
    "light": ("coba dawn", "coba wax"),
    "dark": ("coba dusk", "coba pine"),
}


def velocity_vars(name, mode):
    scheme = SCHEMES[name]

    def color(slot):
        return sharp(scheme, slot)

    def blend(a, b, ratio):
        return "#" + mix(hx(scheme, a), hx(scheme, b), ratio)

    panel, ground = color("panel"), color("background")
    ink = color("foreground")
    muted = blend("comment", "foreground", 0.22) if mode == "light" else color("comment")
    accent_slot = {"coba wax": "badge", "coba dawn": "link"}.get(name, "cursor")
    accent_rgb = ", ".join(str(int(color(accent_slot)[i:i+2], 16)) for i in (1, 3, 5))
    accent = f"rgb({accent_rgb})"
    accent_hover = blend(accent_slot, "bold", 0.08 if mode == "dark" else 0.15)

    # Velocity uses the base ladder for the glass surfaces and chrome. Keep
    # its gradients and translucency, and supply Coba colors at their stops.
    ladder = {
        "00": ground, "05": ground, "10": panel, "20": color("line"),
        "25": blend("line", "selection", 0.5), "30": color("selection"),
        "35": blend("selection", "comment", 0.18),
        "40": blend("selection", "comment", 0.32),
        "50": blend("selection", "comment", 0.60),
        "55": blend("selection", "comment", 0.78), "60": color("comment"),
        "70": muted, "80": blend("comment", "foreground", 0.62),
        "90": ink, "100": color("bold"),
    }
    v = {f"color-base-{step}": value for step, value in ladder.items()}
    for role, slot in zip(
        ("red", "green", "yellow", "blue", "pink", "cyan", "orange", "purple"),
        ("ansi1", "ansi2", "ansi3", "ansi4", "ansi5", "ansi6", "ansi3", "ansi5"),
    ):
        value = color(slot)
        v[f"color-{role}"] = value
        v[f"color-{role}-rgb"] = ", ".join(str(int(value[i:i+2], 16)) for i in (1, 3, 5))
    v.update({
        "background-primary": ground,
        "background-primary-alt": color("line"),
        "background-secondary": panel,
        "background-modifier-border": color("guide"),
        "background-modifier-border-focus": color("cursor"),
        "bg-main-inner": ground,
        "bg-main-outer": panel,
        "settings-background": panel,
        "modal-background": f"color-mix(in srgb, {ground} 88%, transparent)",
        "modal-small-background": "var(--modal-background)",
        "tab-right-fade-alt": f"linear-gradient(to left, {panel} 80%, transparent)",
        "text-normal": ink,
        "text-muted": muted,
        "text-on-accent": ground,
        "text-selection": color("selection"),
        "text-accent": color("link"),
        "text-accent-hover": color("link"),
        "color-accent": accent,
        "color-accent-1": accent,
        "color-accent-2": accent_hover,
        "color-accent-4": f"color-mix(in srgb, {accent} 14%, transparent)",
        "interactive-accent": accent,
        "interactive-accent-hover": accent_hover,
        "link-color": color("link"),
        "link-color-hover": color("link"),
        "link-color-sidebar": color("link"),
        "link-external-color": color("link"),
        "link-external-color-hover": color("link"),
        "code-background": color("line"),
        "paint-image": f"linear-gradient(135deg, {ground} 20%, {panel} 62%, {color('link')} 145%)",
        "paint-description": json.dumps(name),
    })
    v.update({f"h{i}-color": color("bold") for i in range(1, 7)})
    return v


def velocity_paint_rule(selector, name, mode):
    properties = "\n".join(f"  --{key}: {value};"
                           for key, value in velocity_vars(name, mode).items())
    return f"{selector} {{\n{properties}\n}}"


def build_velocity_snippet():
    settings = ["/* @settings\nname: Coba palettes for Velocity\nid: coba-velocity-palettes\nsettings:"]
    rules = []
    for mode, names in VELOCITY_PAINTS.items():
        settings.append(
            f"  - id: coba-velocity-{mode}\n    title: {mode.title()} palette\n"
            "    type: class-select\n    allowEmpty: false\n"
            f"    default: {names[0].replace(' ', '-')}\n    options:\n"
            "      - label: Use Velocity paint job\n"
            f"        value: coba-velocity-stock-{mode}"
        )
        for index, name in enumerate(names):
            slug = name.replace(" ", "-")
            settings.append(f"      - label: {name}\n        value: {slug}")
            selector = f"body.theme-{mode}.{slug}"
            if index == 0:
                alternate = names[1].replace(" ", "-")
                selector += f",\nbody.theme-{mode}:not(.{alternate}, .coba-velocity-stock-{mode})"
            rules.append(velocity_paint_rule(selector, name, mode))
    settings.append("*/")
    out = Path(HERE) / "obsidian" / "snippets"
    out.mkdir(parents=True, exist_ok=True)
    header = "/* Generated by build.py. Designed for Velocity 2.2.1. */"
    (out / "coba-velocity-palettes.css").write_text(
        "\n\n".join([header, "\n".join(settings), *rules]) + "\n", encoding="utf-8"
    )


def build_palette_json():
    with open(os.path.join(HERE, "palette.json"), "w") as f:
        json.dump({n: {k: {"hex": "#" + v[0], "salubra": v[1], "name": v[2]}
                       for k, v in s.items()} for n, s in SCHEMES.items()}, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    ok = check(strict="--strict" in sys.argv)
    build_iterm()
    build_vscode()
    build_micro()
    build_opencode()
    build_pi()
    build_glow()
    build_octarine()
    build_previews()
    build_palette_json()
    build_velocity_snippet()
    build_contrast()
    print("built iterm/, vscode/themes/, micro/colorschemes/, opencode/, pi/, glow/, octarine/, obsidian/snippets/, assets/, palette.json, CONTRAST.md", "(contrast ok)" if ok else "(see warnings)")
