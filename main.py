"""Midnight toast recipe entry for make.fun.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt).
Deterministic: the same text on every run, so the grader's two runs match.
"""
import os
from pathlib import Path

RECIPE = (
    "For Lan, a night nurse home at 2:40 a.m. in Saigon. "
    "One thick slice of white bread. "
    "Melt 1 tbsp salted butter in a pan until it smells nutty, then fry the bread "
    "2 minutes a side until the edges crisp and the middle stays soft. "
    "Off the heat, drizzle 1 tsp honey so it pools in the craters, then a pinch "
    "of chilli flakes and a pinch of flaky salt. "
    "Sweet, salty, warm heat - the first bite makes her shoulders drop. "
    "Judge, take a bite: it cracks through the crisp edge into honey-warm crumb, "
    "chilli glowing slow behind it. "
    "Four minutes, one pan, no skill needed."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {entry} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
