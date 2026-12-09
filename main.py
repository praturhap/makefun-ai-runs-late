"""Writes one deterministic joke line to the output file. Stdlib only."""
import os

LINE = (
    "Sorry I'm late: I hallucinated my commute, arrived at 9:00 sharp, "
    "and filed a very confident report from an office that doesn't exist."
)


def target_path():
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def write(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main():
    path = target_path()
    try:
        write(path)
    except OSError:
        if os.environ.get("OUTPUT_PATH"):
            raise
        write(os.path.join(".", "output", "entry.txt"))


if __name__ == "__main__":
    main()
