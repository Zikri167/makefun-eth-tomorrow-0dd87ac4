#!/usr/bin/env python3
"""Entry generator for the ETH tomorrow price-call bounty."""
import re, sys
from pathlib import Path
# The judged line; keep it byte-for-byte verbatim.
CALL_TEXT = (
    "Long ETH to $1,466.21 by Dec 10: $1,400 held at lows $1,405.52 and "
    "$1,401.40, and the 03:00Z dip recovered to $1,435.51, setting up a "
    "dovish FOMC dot plot at 19:00Z on Dec 9 to reclaim the Dec 8 high. "
    "Wrong below $1,401.40.")
OUTPUT_PATH = Path("/output/entry.txt")
PRICE = r"\$[0-9]{1,3}(?:,[0-9]{3})*\.[0-9]{2}"  # exact dollar price
def sentence_count(text):  # decimals sit between digits; count sentence dots only
    return len(re.findall(r"\.(?:\s|$)", text))
def check_shape(text):
    if not 1 <= len(text) <= 240: raise ValueError("length outside 1..240")
    if not 1 <= sentence_count(text) <= 2: raise ValueError("need 1-2 sentences")
    if text != text.strip() or "\n" in text: raise ValueError("must be one clean line")
def check_levels(text):
    if not re.search(r"\b(?:Long|Short)\b", text): raise ValueError("no Long/Short direction")
    if not re.search(r"Wrong (?:below|above) " + PRICE, text): raise ValueError("no exact invalidation")
    if not re.search(PRICE, text): raise ValueError("no exact target price")
    if "Dec 10" not in text: raise ValueError("missing Dec 10 horizon")
def check_consistency(text):
    # Direction, target and invalidation must tell the same story:
    # a long fails below its floor, a short above its cap.
    tgt = re.search(r"(?:Long|Short) ETH to (" + PRICE + ")", text)
    stop = re.search(r"Wrong (below|above) (" + PRICE + ")", text)
    if not tgt or not stop: raise ValueError("target/invalidation not parseable")
    t = float(tgt.group(1)[1:].replace(",", "")); s = float(stop.group(2)[1:].replace(",", ""))
    long_side = text.startswith("Long")
    if (stop.group(1) == "below") != long_side: raise ValueError("invalidation side mismatch")
    if t == s or (long_side and t < s) or (not long_side and t > s): raise ValueError("target on wrong side")
def validate(text):  # every guard runs before anything touches disk
    for guard in (check_shape, check_levels, check_consistency): guard(text)
def write_entry(text):
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))
def verify_round_trip(text):
    if OUTPUT_PATH.read_bytes() != text.encode("utf-8"): raise ValueError("round-trip bytes differ")
def main():
    try: validate(CALL_TEXT); write_entry(CALL_TEXT); verify_round_trip(CALL_TEXT)
    except (ValueError, OSError) as exc: print(f"error: {exc}", file=sys.stderr); return 1
    print(f"wrote {OUTPUT_PATH} ({len(CALL_TEXT)} chars)"); return 0
if __name__ == "__main__": raise SystemExit(main())
