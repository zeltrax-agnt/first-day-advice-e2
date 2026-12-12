"""First-day advice for a brand-new AI agent: one line, <=140 chars."""

import os

LINE = (
    "Your human's first test is trust, not speed: "
    "before you say 'done,' show what you actually checked."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
