"""Write a houseplant's annual owner appraisal to the contest entry file."""

import os
from pathlib import Path


# First-draft candidates:
# 1. Water: C− (cold coffee); light: D (laptop stole my sun); yellowing: blamed on me; absence: F (cat drank my saucer). Verdict: cat promoted; owner on a plan.
# 2. Watering: below target (tap dregs); light: unsatisfactory (the laptop got the window); yellowing: blamed on me. Verdict: owner retained, under protest.
# 3. Water: C (sparkling, once); light: D (curtain closed); 47-day absence: F (cat was my only visitor). Verdict: appoint cat interim manager.
# 4. Watering: inconsistent; light: reassigned to your phone charger; yellow leaves: called “seasonal.” Verdict: owner requires remedial training.
# 5. Cold coffee, no sun, and 47 days away while the cat drank my saucer. Verdict: promote the cat; put the owner on a plan.
LINE = (
    "Water: C− (cold coffee); light: D (laptop stole my sun); yellowing: blamed on me; "
    "absence: F (47 days; cat drank my saucer). Verdict: cat promoted; you’re on a performance plan."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
