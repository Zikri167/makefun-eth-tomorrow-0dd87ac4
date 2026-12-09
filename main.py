from pathlib import Path

ENTRY = (
    "Long ETH to $1,466.21 by Dec 10: $1,400 held at lows $1,405.52 and "
    "$1,401.40, and the 03:00Z dip recovered to $1,435.51, setting up a "
    "dovish FOMC dot plot at 19:00Z on Dec 9 to reclaim the Dec 8 high. "
    "Wrong below $1,401.40."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
