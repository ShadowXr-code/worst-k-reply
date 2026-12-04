"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.
Deterministic, stdlib only.
"""

import os

EXCUSE = "I read your three paragraphs twice, drafted a beautiful reply in my head, then sent 'k' — which is what my brain said at paragraph two."


def main():
    text = EXCUSE
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"excuse is {len(text)} chars, gate is 1-280")
    if not text.strip():
        raise SystemExit("excuse is only whitespace")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the excuse byte-for-byte")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
