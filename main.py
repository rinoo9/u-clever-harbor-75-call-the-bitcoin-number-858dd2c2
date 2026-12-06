#!/usr/bin/env python3
"""Call the Bitcoin Number — round 3 (final).

Bitcoin price at 00:00 UTC on 8 December 2026.

What's wrong: the market sold Bitcoin 26% in a week over a whiteboard
rumor — OpenAI supposedly proving P=BQP, i.e. quantum computers breaking
crypto — and then the very AI labs behind the scare said there is no
immediate public threat. The panic low of $40,833 held, the price is
already back near $44,300, and $9B of leverage got flushed out. The
sellers already sold; what's left is the snap-back.
Entry verified: 249 chars, single line, no trailing newline.
"""
import os

LINE = (
    "Bitcoin will trade at $47,000 at 00:00 UTC on 8 December 2026 — "
    "the $40,833 panic low held, the P=BQP quantum scare got debunked by "
    "the very labs that sparked it, and $9B of flushed leverage means the "
    "only sellers left are the ones who already sold."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
