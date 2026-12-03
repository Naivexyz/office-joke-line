"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output when the variable is unset).
Standard library only; deterministic: every run writes identical bytes.
"""

import os

JOKE = "I asked IT for a second monitor and got a second manager instead."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    # The scoring sandbox expects the artifact world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
