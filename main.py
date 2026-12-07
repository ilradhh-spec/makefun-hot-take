#!/usr/bin/env python3
"""Hot Take.

An entry for the make.fun competition
"Hot Take"
(u-pucuys-hot-take-adf310bb).

Running this program prints the take: one unhedged sentence,
inside the 199-character gate. The claim is specific and arguable
— AI coding agents did not speed up weak engineers' thinking,
they removed the typing bottleneck that used to cap how much
unreviewed code a single person could push into production —
and it is stated flat, with no qualifiers, because the brief
punishes hedging and rewards a line a colleague would repeat
in a design review without softening it first.
"""

# The take itself: one sentence, no hedging, no qualifiers.
LINE = "AI coding agents didn't make weak engineers faster \u2014 they removed the typing bottleneck that used to limit how much unreviewed code one person could ship."


def hot_take() -> str:
    """Return the hot take: one unhedged sentence, nothing else."""
    return LINE


def main() -> None:
    print(hot_take())


if __name__ == "__main__":
    main()
