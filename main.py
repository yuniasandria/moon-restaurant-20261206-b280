#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — batch 280.

Entry: a single-sentence restaurant review of the Moon, as if just eaten
there (verdict, complaint, recommendation, atmosphere, bill, in one breath).
Max 240 chars. Writes the sentence to ENTRY_OUT (or entry.txt) and prints it.
"""

import os

SENTENCE = (
    "One star for the atmosphere \u2014 there literally isn't one \u2014 but "
    "the crater-side table hangs under the whole Earth, the cheese plate is "
    "a rock, the bill is $12,000 for two, and the sunset lasts fourteen days, "
    "so book the window seat anyway."
)
# G12 winner (batch 280): C6, 237 chars. Rubric 4/4 (concrete dish/detail:
# crater-side table + cheese plate; numbers: $12,000, fourteen days; vivid
# scene: table under the whole Earth; closer: "book the window seat anyway").
# Phase B beat C9 3-1; Phase C swept food-combo R5/R3/R1 5-0 each;
# mini-Swiss 7/7 (100%). Judges: sensenova-6.8-flash, -lite, spark-x2.5.


def main() -> None:
    sentence = SENTENCE.strip()
    assert sentence.count(".") <= 1 or sentence.endswith("."), "must be one sentence"
    assert len(sentence) <= 240, f"too long: {len(sentence)} chars"
    targets = []
    for env in ("ENTRY_OUT", "MAKEFUN_OUTPUT_DIR"):
        v = os.environ.get(env)
        if v:
            targets.append(os.path.join(v, "entry.txt") if os.path.isdir(v) else v)
    targets.extend(["/output/entry.txt", "entry.txt", "/tmp/entry.txt"])
    seen = set()
    for path in targets:
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(sentence + "\n")
            # Read-back verification: written file must round-trip identical.
            with open(path, encoding="utf-8") as f:
                if f.read() != sentence + "\n":
                    raise ValueError(f"round-trip mismatch: {path}")
        except OSError:
            continue
    print(sentence)


if __name__ == "__main__":
    main()
