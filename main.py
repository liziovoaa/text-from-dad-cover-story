"""Text From Dad: one line, written to /output/entry.txt.

The joke is the cover story: Dad has already told Mum the kid called,
and now the kid has to make it true before Dad gets cross-examined.
Signed the way dads sign texts, because of course he did.
"""

import os

LINE = (
    "Your mother thinks you called yesterday. "
    "Call her today before she asks me what you said. - Dad"
)


def main() -> None:
    # The gate: one line, 1-160 characters, not only white space.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 160, LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
