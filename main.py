"""Call the Bitcoin number -- make.fun entry.

Writes one Bitcoin price call for 00:00 UTC 8 December 2026, with one
sentence of reasoning, to /output/entry.txt. Standard library only, and
fully deterministic: the same bytes every run.
"""

import os

# The single price call. Exactly one line, 209 characters, within the
# 280-character limit for this bounty.
PRICE_CALL = (
    "Bitcoin will trade at $41,200 at 00:00 UTC on 8 December 2026. "
    "Heavy ETF selling plus AI-encryption fears keep momentum down, "
    "so the fall from $45,500 keeps grinding toward the $41,034 low "
    "instead of bouncing."
)

MAX_CHARS = 280
OUT_PATH = "/output/entry.txt"


def check_call(text):
    """Make sure the call is a single line inside the character limit."""
    if "\n" in text:
        raise ValueError("price call must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "price call is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("price call is empty")


def main():
    check_call(PRICE_CALL)
    out_dir = os.path.dirname(OUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PRICE_CALL + "\n")
    # Read the file back and confirm it holds exactly the call we meant.
    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        saved = handle.read().rstrip("\n")
    if saved != PRICE_CALL:
        raise ValueError("written entry does not match the price call")
    print("wrote %d characters to %s" % (len(PRICE_CALL), OUT_PATH))


if __name__ == "__main__":
    main()
