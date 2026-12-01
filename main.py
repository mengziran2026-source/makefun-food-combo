"""Write the one-line food-combo defense to entry.txt."""

import os

# Write entry.txt as UTF-8 with no trailing newline.
LINE = "I smear white miso on a ripe Fuyu persimmon, the paste salting the honeyed flesh until it tastes like a plum that went to finishing school."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
