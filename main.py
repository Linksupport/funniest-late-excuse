"""Write the final joke line to /output/entry.txt (with local fallback) and print it.

Why this line: "A raccoon took my left loafer hostage and demanded three string
cheeses before it would even open negotiations." won the four-round bake-off
recorded in candidates.md. The premise is believable-weird (raccoons really do
steal shoes and love string cheese), every noun is concrete (raccoon, left
loafer, three string cheeses), and the tag "before it would even open
negotiations" reframes the ransom as merely the opening move — the word
"even" implies an entire unwritten saga of hard bargaining, so the reader
completes the joke themselves. Read cold, it parses in a single breath, the
ransom frame locks in at "hostage", and the last stressed syllable is the
punchline. It beat the parrot (which explains its own joke after the fact)
and the magician (which makes the reader assemble two hops before laughing).
See candidates.md for the full evaluation, ranking, and polish log.
"""

import os

FINAL_LINE = (
    "A raccoon took my left loafer hostage and demanded three string cheeses "
    "before it would even open negotiations."
)

assert 1 <= len(FINAL_LINE) <= 160, (
    f"FINAL_LINE must be 1-160 characters, got {len(FINAL_LINE)}"
)
assert "\n" not in FINAL_LINE, "FINAL_LINE must be a single line"


def main() -> None:
    targets = ["/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")]
    written = None
    for base in targets:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(FINAL_LINE + "\n")
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise RuntimeError("could not write entry.txt to any output directory")
    print(FINAL_LINE)


if __name__ == "__main__":
    main()
