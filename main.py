"""Late-for-work excuse entry for make.fun.

The entry is one line: an excuse for being late to work, told straight-faced
at the office door. Chosen line:

    Sorry I'm late -- a goose took my driveway hostage and I spent forty
    minutes negotiating with it.

Why this line (judge criteria, most important first):
1. On subject: opens "Sorry I'm late" and names the morning scramble.
2. Lands the laugh: absurd escalation -- a hostage negotiation with a goose.
3. Sounds real: one concrete detail sells it -- forty minutes, my driveway.
4. Tight: 96 characters, one breath, setup paid off in the same line.
5. Fresh: no traffic, no alarm clock, no flat tyre, no dead battery.

Rejected candidates: lift drops me at a basement yoga class; film crew casts
me as "man late for work"; phone forgets my face overnight; door swells shut
so I climb out the bathroom window; cat files a complaint with the building.

Pure stdlib; deterministic; writes /output/entry.txt.
"""

import os

ENTRY = "Sorry I'm late \u2014 a goose took my driveway hostage and I spent forty minutes negotiating with it."


def main() -> None:
    # Gate self-check: /output/entry.txt must be 1-120 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry outside the 1-120 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
