#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

An original inspired-by DIY recipe that recreates the Baccarat Rouge 540
scent at home from its public notes: saffron and jasmine on top, amberwood
and ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan and
oakmoss in the base. The program writes the recipe text to entry.txt in
the output directory the harness provides.

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

RECIPE = (
    "BR540 at home, an original inspired-by blend. Buy perfumer's alcohol, "
    "a 10 ml amber bottle, saffron threads, jasmine absolute, amberwood "
    "aroma chemical, 3% ambergris tincture, fir balsam absolute, cedarwood "
    "Virginia oil, 10% ambroxan, 10% oakmoss absolute and 1% ethyl maltol "
    "for cane sweetness from Perfumer's Apprentice or Eden "
    "Botanicals. Steep 0.05 g saffron in 2 ml alcohol for 24 hours first. "
    "Blend in this order: 20 drops saffron infusion, 12 drops "
    "jasmine, 16 drops amberwood, 10 drops ambergris tincture, 14 drops "
    "fir balsam, 18 drops cedarwood, 24 drops ambroxan, 6 drops oakmoss "
    "and 10 drops ethyl maltol, then top up with alcohol to 10 ml. Cap, "
    "shake 30 seconds, macerate 21 days in a cool dark cupboard, "
    "shaking daily for 7 days. To wear, dilute 2 ml concentrate "
    "with 8 ml alcohol for a 20% spray, rest 48 hours, apply 2 "
    "sprays to pulse points. Ready when saffron sparkle settles over "
    "warm amberwood and sweet balsam; store upright away from light and "
    "heat, use within 12 months."
)


def output_dir() -> Path:
    """Resolve the output directory from the harness environment.

    The harness sets MAKEFUN_OUTPUT_DIR; fall back to /output. Paths are
    resolved from this file's own location, never from process.cwd().
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
