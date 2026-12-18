#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (round 2 polish).

Competition: u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460
Format: write ONE line, at most 140 characters, to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR when set, else /output).
Judged pairwise on: on-subject confession, genuine laugh/wince,
specificity, originality, punch and rhythm in very few words.

Round 1 landed near the bottom with a car/tomato mishap, so this round
takes a completely fresh angle: a folk remedy obeyed literally, with
the damage and the punchline arriving in the same final clause.

Three original candidates drafted in-session:
  A. "Grandma swore butter fixes burns, so I seasoned my own forearm
     -- the ER nurse asked if I wanted it medium-rare." (111 chars)
  B. "'Fake it till you make it,' so I nodded through the dentist's
     allergy question and woke up introducing myself to a ceiling fan
     named Gerald." (140 chars)
  C. "'Confidence is key,' so when the pilot asked if a doctor was
     onboard, I stood up -- age 14, holding a toy stethoscope."
     (117 chars)

Rejected B: funny image, but the advice is a cliche slogan and the
payoff needs the full 140 characters to set up, so it reads slower.
Rejected C: crisp, but "confidence" lines are a crowded angle and the
stakes stay hypothetical -- nobody actually gets hurt.
Chosen A: the advice is concrete folk wisdom, the follow-through is
obedient and visual ("seasoned my own forearm"), and the last clause
flips the victim into a steak order, landing laugh and wince together
in the fewest words.
"""

import os

LINE = (
    "Grandma swore butter fixes burns, so I seasoned my own forearm "
    "\u2014 the ER nurse asked if I wanted it medium-rare."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line, not only whitespace.
    assert LINE == LINE.strip() and LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the one judged line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
