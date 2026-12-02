"""One-Star Reviews of Planet Earth (make.fun program/v1).

Writes a single-line, one-star review of Planet Earth to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
The review must be 1-159 characters, one line, UTF-8.
"""

import os

REVIEW = (
    "One star. Beautiful planet, terrible landlord \u2014 the heating's been "
    "broken for years, the neighbours are at war, and the deposit is "
    "non-refundable."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = REVIEW.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
