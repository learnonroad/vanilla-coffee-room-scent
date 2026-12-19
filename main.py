"""Write the vanilla-coffee room scent recipe to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Vanilla-coffee room scent, one small spray bottle. You need: 60 g "
    "distilled water, 25 g vodka or perfumer's alcohol, 6 g strong cold-brew "
    "coffee concentrate, 2 g vanilla extract, 1 g glycerin, 0.3 g ground "
    "cinnamon steeped then strained out. Method: whisk the glycerin into the "
    "alcohol, stir in vanilla and coffee, then add water slowly; rest 48 "
    "hours in a dark cupboard, shaking once a day. Strain through a coffee "
    "filter into a 100 ml spray bottle. Use: 3 to 4 sprays on curtains or a "
    "cushion, never on silk or polished wood; test a hidden patch first. It "
    "smells like a cafe at closing time: warm vanilla first, roasted coffee "
    "under it, cinnamon only at the edge. Keeps about 2 months; discard if "
    "it turns cloudy or sour."
)


def write_entry(text: str) -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def entry_text() -> str:
    return ENTRY_TEXT


def main() -> None:
    write_entry(entry_text())


if __name__ == "__main__":
    main()
