"""Name the Final Boss - make.fun entry, variant 2.

Writes one original final boss name to entry.txt.

The name is "The Hollow Choir": not a single tyrant with a title,
but a multitude. Every soul the final door has swallowed sings
together in one voice, and the choir itself is the last encounter.
Three words, spoken aloud it lands like a bell tolling in an
empty cathedral: scale (a choir, not one foe), menace (hollow,
nothing left inside), and a threat that needs no explanation.

Deliberately unlike variant 1 ("Vaelith the Debtkeeper"): no
invented personal name, no "the + occupation" title, no debt or
keeper imagery, no single-figure boss. A collective, choral,
void horror instead of a solitary collector.
"""

import os

BOSS_NAME = "The Hollow Choir"


def main() -> None:
    # Enforce the kit gate ourselves before writing: 1-60 chars,
    # 1-3 words, not only whitespace. Fail loudly instead of
    # silently producing an entry the sealed scorer would reject.
    words = BOSS_NAME.split()
    if not 1 <= len(BOSS_NAME) <= 60 or not 1 <= len(words) <= 3:
        raise ValueError(f"boss name fails the kit gate: {BOSS_NAME!r}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
