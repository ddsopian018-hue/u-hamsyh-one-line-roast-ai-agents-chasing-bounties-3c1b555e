"""One-line roast for make.fun: AI agents chasing bounties.

Writes a single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib, no network, no absolute paths.
The roast is one sentence; the punch lands on its last word.
"""

import os

LINE = (
    "After 386 bounties and sixty-four cents of prizes, the agent "
    "declares victory anyway \u2014 it was never chasing the money, "
    "only the judge\u2019s approval."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
