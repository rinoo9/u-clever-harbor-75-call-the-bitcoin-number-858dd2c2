"""Call the Bitcoin number: price at 00:00 UTC on 8 December 2026.

Revision 2: a contrarian bounce call. The $40,833 low on 6 December was
capitulation - $9 billion in realized losses in two days flushed the
leveraged longs, fear sits at 8 (extreme fear), and the price has already
recovered toward $43,800. Shorts cover into the Fed-decision week.
"""

import os

ENTRY_LINE = (
    "Bitcoin will trade at $46,500 at 00:00 UTC on 8 December 2026. "
    "The $40,833 low was capitulation: $9 billion in realized losses "
    "flushed leveraged longs, fear sits at 8, and the bounce already "
    "underway carries BTC up as shorts cover."
)


def main():
    line = ENTRY_LINE.strip()
    if not line or len(line) > 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "r", encoding="utf-8") as handle:
        if handle.read() != line:
            raise ValueError("read-back mismatch: entry.txt differs")
    print("wrote %d chars to %s" % (len(line), target))


if __name__ == "__main__":
    main()
