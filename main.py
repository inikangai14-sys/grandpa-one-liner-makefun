"""Write Grandpa's one-liner to entry.txt (no trailing newline)."""

import os

# Final line after full pairwise judging of 14 variants: warm, concrete
# (named cousin, 1998), and the inheritance callback lands the punchline.
LINE = (
    "I put your name on my toolbox in 1998 so you'd inherit it. "
    "Your cousin Mike keeps borrowing your inheritance and bringing it back empty."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
