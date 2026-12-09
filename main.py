"""make.fun entry: "Small Refactor, 214 Files, One Line".

Writes a single-line commit message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only.
"""

import os
import stat

ENTRY = "refactor: renamed one thing in 214 files; everything is fine"


def main() -> None:
    # Gate check, mirroring the competition's scorer: one line,
    # 1-140 characters, not only whitespace.
    if not ENTRY or len(ENTRY) > 140 or "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry fails the 1-line / 1-140-char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
