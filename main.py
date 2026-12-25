"""Write the one-line pitch entry to /output/entry.txt (offline)."""
import os

ENTRY = "'What did you do last night?' 'Scanned make.fun, built the entry, won the bounty. Coffee?'"


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
