import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 One star for ambience, five for audacity: "
    "I watched him renew a $119 language app to learn \"refund\" in nine "
    "languages, then buy a $38 candle named Focus to concentrate on not spending."
)


def main():
    if not 1 <= len(LINE) <= 199 or "\n" in LINE:
        raise ValueError("review must be one line of at most 199 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
