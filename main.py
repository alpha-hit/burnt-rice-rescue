"""Save the Burnt Rice: a three-step kitchen rescue.

Three original candidates were drafted for this entry:

A. Wet-towel brake: kill the heat, park the pot on a cold wet towel,
   never stir; spoon the pale top rice into a wide bowl stopping 2 cm
   above the crust; spread thin, fork-fluff and rest uncovered so the
   smoky steam escapes.
B. Bread sponge: rest with the lid ajar, lift the top rice over a 2 cm
   buffer, then cover it with a dry bread slice for 5 minutes to sponge
   up smoke before fluffing. Rejected: bread is not guaranteed to be at
   hand, and a slice sitting on hot rice can dampen the top grains.
C. Damp-towel lid: vent on a cold burner, spoon shallowly into a bowl,
   then cover with a damp towel for 5 minutes to trap the smell before
   fluffing. Rejected: trapping steam under a damp towel risks wet,
   mushy rice, and the smell claim is weaker than open venting.

Candidate A wins: it uses only a pot, towel, spoon, bowl and fork, adds
no water (so the grains stay separate), keeps a measured 2 cm buffer
between dinner and every dark grain, and vents the smoke instead of
sealing it in.
"""

import os
from pathlib import Path

ENTRY = (
    "1. Kill heat; park the pot on a cold wet towel for 2 minutes. "
    "Never stir: char climbs.\n"
    "2. Spoon the pale top rice into a wide bowl, stopping 2 cm above "
    "the crust; abandon dark grains.\n"
    "3. Spread thin, fork-fluff, rest uncovered 3 minutes so smoky "
    "steam escapes. Dinner survives!"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
