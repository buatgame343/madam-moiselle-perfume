"""Madam Moiselle Perfume — make.fun entry.

Writes the short DIY 'inspired by' recipe to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Reads nothing from
MAKEFUN_INPUT_DIR; the entry is a fixed, self-contained text.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Madam Moiselle, inspired-by: in a clean amber glass bottle, blend "
    "30ml perfumer's alcohol with 12 drops orange, 8 mandarin, 6 bergamot, "
    "6 orange blossom; add 6 Turkish rose, 5 jasmine, 4 ylang ylang, "
    "3 mimosa; finish with 5 patchouli, 4 white musk, 4 vanilla, 3 vetiver, "
    "2 tonka, 2 opoponax. Shake gently, then macerate 4 weeks in a cool dark "
    "place, shaking once a week, then filter through coffee filter paper "
    "and rest 2 days before use. Spray lightly on clothes or pulse points. "
    "Safety: patch-test diluted on skin for 24h, never apply undiluted, "
    "keep away from flame, label the bottle with the date and ingredients."
)


REQUIRED_NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry = ENTRY_TEXT.strip()
    if not entry:
        raise ValueError("Entry text must not be empty")
    # Fidelity check: every listed scent note must appear in the recipe.
    missing = [note for note in REQUIRED_NOTES if note not in entry]
    if missing:
        raise ValueError(f"Entry is missing scent notes: {missing}")
    if not 600 <= len(entry) <= 900:
        raise ValueError(
            f"Entry should be 600-900 characters, got {len(entry)}"
        )

    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(f"Input dir: {input_dir}")
    print(f"Wrote entry.txt ({len(entry)} characters) to {output_dir}")


if __name__ == "__main__":
    main()
