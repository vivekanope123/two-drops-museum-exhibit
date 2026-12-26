"""Two Drops, Museum Exhibit: one note, 180 characters max.

Gate: /output/entry.txt, UTF-8, 1-180 characters.
Judge order: passive-aggressive note taped to a shared coffee
machine about the two drops left in the pot; instant laugh on
first read; razor-sharp office satire with a polite surface;
one clear tight line, easy to picture above the pot; specific
and fresh, turning the two drops into the detail that cuts.
Drafts are scored in that order. The winner opens with the
polite "Bless you", demotes the two drops to a museum exhibit
(proof coffee once existed), and lands the sting on the real
crime: still not starting a fresh pot.
"""

import os

# (line, on_subject, instant_laugh, satire, tight, fresh)
DRAFTS = [
    (
        "Bless you for leaving two drops: proof coffee existed, "
        "a museum exhibit for the 9 a.m. queue, and somehow "
        "still not a reason to start a fresh pot.",
        5, 5, 5, 5, 5,
    ),
    (
        "Thanks for leaving two drops — enough to prove coffee "
        "existed, not enough to excuse you from making the "
        "next pot.",
        5, 4, 5, 5, 4,
    ),
    (
        "Lovely of you to leave two drops: just enough for the "
        "pot to remember coffee, and for the rest of us to "
        "start a fresh one like adults.",
        5, 4, 4, 4, 4,
    ),
    (
        "Please remember to make a new pot of coffee when you "
        "finish the old one, thank you everyone.",
        3, 1, 1, 4, 1,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    # Specificity guard: polite opener, museum demotion and the
    # fresh-pot sting must survive any future edit.
    for marker in ("Bless you", "two drops", "museum exhibit",
                   "fresh pot"):
        assert marker in line, marker
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
