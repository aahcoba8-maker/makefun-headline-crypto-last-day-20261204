"""The Headline From Crypto's Last Day -- make.fun entry.

Writes a single newspaper headline line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt when the variable is not set).
"""

import os

HEADLINE = (
    "Crypto Dies Intestate; Its Sole Heir, a Cat Named Satoshi, "
    "Sells 14,000 Wallets for One Tin of Tuna at 8:47 A.M."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
