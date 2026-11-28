#!/usr/bin/env python3
"""Checks for the colour maths in build.py. Run: python3 test_build.py

check() guards the palettes. This guards check(): if contrast() or delta_e()
were wrong, every scheme would pass a gate that means nothing.
"""
import json
import os
from pathlib import Path

import build as b


def close(a, x, tol=0.5):
    assert abs(a - x) <= tol, f"{a} != {x} (tol {tol})"


def test_contrast():
    # The two fixed points of the WCAG ratio.
    close(b.contrast("ffffff", "000000"), 21.0, 0.01)
    close(b.contrast("808080", "808080"), 1.0, 0.01)
    # Symmetric: the formula sorts its inputs.
    close(b.contrast("ff0000", "00ff00"), b.contrast("00ff00", "ff0000"), 0.001)
    # A published value: #767676 is the darkest grey passing 4.5 on white.
    assert b.contrast("767676", "ffffff") >= 4.5
    assert b.contrast("777777", "ffffff") < 4.5


def test_delta_e():
    assert b.delta_e("abcdef", "abcdef") == 0.0
    # White to black is analytically exact: dL* is 100, both chromas are 0, so
    # every weighting term collapses to 1 and dE is just dL*.
    close(b.delta_e("ffffff", "000000"), 100.0, 0.01)
    # Symmetric, and monotone in the obvious direction.
    close(b.delta_e("c0392b", "2980b9"), b.delta_e("2980b9", "c0392b"), 0.001)
    assert b.delta_e("ffffff", "000000") > b.delta_e("ff0000", "fe0000")
    # The gate's own threshold: two slots at dE 12 are the borderline case it
    # is written around, so a pair well inside it must score below.
    assert b.delta_e("7bbac7", "7cbbc8") < 12


def test_mix():
    assert b.mix("000000", "ffffff", 0.0) == "000000"
    assert b.mix("000000", "ffffff", 1.0) == "ffffff"
    assert b.mix("000000", "ffffff", 0.5) == "808080"


def test_schemes_pass_their_own_gate():
    assert b.check(), "a shipped scheme fails check()"


def test_every_scheme_is_complete():
    slots = set(b.WAX)
    for name, s in b.SCHEMES.items():
        assert set(s) == slots, f"{name} slot set differs from coba wax"
        for slot, (hexv, _id, _n) in s.items():
            assert len(hexv) == 6 and all(c in "0123456789abcdef" for c in hexv), \
                f"{name} {slot} is not a 6-digit lowercase hex: {hexv}"


def test_octarine_sets_every_variable():
    # Octarine has no :root fallback, so an omitted variable renders as nothing.
    keys = None
    for name in b.SCHEMES:
        v = b.octarine_vars(name, b.SCHEMES[name])
        assert len(v) == 27, f"{name} emits {len(v)} variables, expected 27"
        keys = keys or set(v)
        assert set(v) == keys, f"{name} emits a different variable set"


def test_micro_themes_match_generated_files():
    terminal = os.path.join(b.HERE, "micro", "colorschemes", "coba.micro")
    assert open(terminal).read() == b.MICRO_TERMINAL_THEME

    for slug, name in (("coba-wax", "coba wax"), ("coba-pine", "coba pine"),
                       ("coba-dawn", "coba dawn"), ("coba-dusk", "coba dusk")):
        path = os.path.join(b.HERE, "micro", "colorschemes", slug + ".micro")
        assert open(path).read() == b.micro_theme(b.SCHEMES[name])


def test_opencode_themes_are_complete_and_resolvable():
    extra = {
        "diffAddedBg", "diffRemovedBg", "diffContextBg",
        "diffAddedLineNumberBg", "diffRemovedLineNumberBg",
    }
    expected = set(b.OPENCODE_SLOTS) | extra
    for light, dark in (("coba wax", "coba pine"), ("coba dawn", "coba dusk")):
        output = b.opencode_theme(light, dark)
        assert set(output["theme"]) == expected
        for name, value in output["theme"].items():
            assert set(value) == {"dark", "light"}, f"{name} is not adaptive"
            for reference in value.values():
                assert reference in output["defs"], f"unresolved colour {reference}"


def test_pi_themes_are_complete_resolvable_and_readable():
    for slug, name, appearance in (
        ("coba-wax", "coba wax", "light"),
        ("coba-pine", "coba pine", "dark"),
        ("coba-dawn", "coba dawn", "light"),
        ("coba-dusk", "coba dusk", "dark"),
    ):
        path = Path(b.HERE, "pi", slug + ".json")
        output = json.loads(path.read_text(encoding="utf-8"))
        assert output == b.pi_theme(slug, b.SCHEMES[name], appearance)
        assert output["name"] == slug and output["appearance"] == appearance
        assert len(output["colors"]) == 56

        variables = output["vars"]
        for value in (*output["colors"].values(), *output["export"].values()):
            assert value in variables or value.startswith("#"), f"unresolved Pi colour {value}"

        def resolved(value):
            return variables.get(value, value)[1:]

        surfaces = [
            ("userMessageText", "userMessageBg"),
            ("customMessageText", "customMessageBg"),
            ("toolTitle", "toolPendingBg"),
            ("toolTitle", "toolSuccessBg"),
            ("toolTitle", "toolErrorBg"),
            ("toolOutput", "toolPendingBg"),
            ("toolOutput", "toolSuccessBg"),
            ("toolOutput", "toolErrorBg"),
        ]
        for ink, ground in surfaces:
            ratio = b.contrast(resolved(output["colors"][ink]), resolved(output["colors"][ground]))
            assert ratio >= 4.5, (slug, ink, ground, ratio)


def test_glow_text_contrast():
    for name, scheme in b.SCHEMES.items():
        path = Path(b.HERE, "glow", name.replace(" ", "-") + ".json")
        style = json.loads(path.read_text(encoding="utf-8"))
        background = style["document"]["background_color"]
        assert background == b.sharp(scheme, "background")
        for group, rules in style.items():
            if "color" in rules:
                bg = rules.get("background_color", background)
                assert b.contrast(rules["color"][1:], bg[1:]) >= 4.5, (name, group)
        chroma = style["code_block"]["chroma"]
        bg = chroma["text"]["background_color"]
        for token, rules in chroma.items():
            assert b.contrast(rules["color"][1:], bg[1:]) >= 4.5, (name, token)


def test_velocity_snippet_paint_options_and_text_contrast():
    css = Path(b.HERE, "obsidian", "snippets", "coba-velocity-palettes.css").read_text(encoding="utf-8")
    for mode, paints in b.VELOCITY_PAINTS.items():
        options = css.split(f"id: coba-velocity-{mode}", 1)[1].split("  - id:", 1)[0].split("*/", 1)[0]
        assert f"default: {paints[0].replace(' ', '-')}" in options
        assert f"value: coba-velocity-stock-{mode}" in options
        for paint in paints:
            slug = paint.replace(" ", "-")
            assert f"label: {paint}\n        value: {slug}\n" in options
            block = css.split(f"body.theme-{mode}.{slug}", 1)[1].split("{", 1)[1].split("}", 1)[0]
            props = dict(line.strip()[2:-1].split(": ", 1) for line in block.strip().splitlines())
            assert props["background-primary"] == b.sharp(b.SCHEMES[paint], "background")
            for ink, surface in (
                ("text-normal", "background-primary"),
                ("text-muted", "background-secondary"),
                ("link-color", "background-primary"),
                ("text-on-accent", "interactive-accent-hover"),
            ):
                assert b.contrast(props[ink][1:], props[surface][1:]) >= 4.5, (paint, ink)


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"ok  {t.__name__}")
    print(f"\n{len(tests)} passed")
