#!/usr/bin/env python3
"""Entry for make.fun bounty u-febri-yudila-the-one-liner-open-efd6e7a9.

The One-Liner Open: one witty line of up to 280 characters.

The line: a will, and the cloud. The setup is a person asking AI to
write their will; the punchline turns "the cloud" two ways at once --
the afterlife's cloud and the data cloud -- so the AI leaves everything
to the very place it lives. No setup beyond the sentence itself, no
niche knowledge, every word earning its place.

This program writes that one line to /output/entry.txt. No network,
no randomness, no timestamps: running it twice writes identical bytes
both times.
"""

import os

LINE = "I asked AI to write my will; it left everything to the cloud."

# The gate requires 1 to 280 characters of non-blank UTF-8 text.
# Fail loudly here rather than ever writing an entry that cannot be judged.
assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry line outside the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Self-check: read the file back and verify it byte-for-byte, so a
    # truncated write, wrong encoding or stray byte can never reach the
    # judge silently. Fail loudly instead of submitting a bad entry.
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit(
            "entry.txt verification failed: written bytes do not match "
            f"the line ({len(actual)} bytes on disk, "
            f"{len(expected)} expected)"
        )
    text = actual.decode("utf-8")
    if not 1 <= len(text.rstrip("\n")) <= 280 or not text.strip():
        raise SystemExit("entry.txt verification failed: line outside the gate")
    print(LINE)


if __name__ == "__main__":
    main()
