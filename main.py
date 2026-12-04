#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line (make.fun).

Writes one sales line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). The line sells a candle to the sun: the buyer is
named, the number is real (the sun is 4.6 billion years old), the price
is named, and the laugh lands in the last few words, as the consequence
of buying. Deterministic, standard library only, no network.
"""
import os

LINE = ("Sol, 4.6 billion years and never a day off \u2014 this $4 candle "
        "is the one light you don't have to make, and tonight something "
        "else burns for you.")
# Two runners-up, kept out of the entry: a raincoat for a desert walker
# ("Amir, ... the desert finally owes you weather") and an umbrella for
# a fish ("Marina, ... the rain finally has somewhere to go"). The candle
# wins: the number is a fact, not an invention, and "tonight something
# else burns for you" closes the sale instead of summarising it.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote", path, len(LINE), "characters")


if __name__ == "__main__":
    main()
