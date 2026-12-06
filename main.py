#!/usr/bin/env python3
"""Call the Bitcoin number -- make.fun entry. Writes one Bitcoin price call for 00:00 UTC 8 Dec 2026 with one sentence of reasoning (at most 280 characters) to /output/entry.txt. Pure standard library, deterministic: the same bytes on every run."""
import os

LINE = "Bitcoin will trade at $41,200 at 00:00 UTC on 8 December 2026. Heavy ETF selling plus AI-encryption fears keep momentum down, so the fall from $45,500 keeps grinding toward the $41,034 low instead of bouncing."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))

if __name__ == "__main__":
    main()
