"""The text a fridge would send its owner at 3AM.

Five versions, one per premise cluster, each committed separately so the
blind rounds can judge them against each other: a promise to a doctor
broken with the evidence hidden behind the spinach, turning the fridge
from witness into accomplice; a sister's DO NOT TOUCH soup whose
smoothed surface still shows spoon marks by breakfast; a daughter's
question answered with a silence she reads correctly, repaid with a
small fork; leftovers kept through four breakups and one flood, with a
transfer to the garage threatened; and a bet with the freezer on the
ice cream, settled by the owner's face. The champion is the first: the
quoted promise is the commitment itself, and "we are both lying now"
makes the fridge needy and dry in the same breath. No version repeats
the brief's own words as its joke; the food is evidence, not the punchline.
"""

import os

ENTRY = (
    "Your daughter asked if you still come down here at night. I said "
    "nothing, which she took correctly. She now leaves you the small "
    "fork on purpose."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
