"""Write the final line to /output/entry.txt (with local fallback) and print it."""

import os

FINAL_LINE = (
    "A raccoon took my left loafer hostage and demanded three string cheeses "
    "before it would even open negotiations."
)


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
