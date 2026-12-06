"""Bitcoin price call for 00:00 UTC on 8 December 2026 (short-covering view)."""
from pathlib import Path

CALL = (
    "$46,850 at 00:00 UTC on 8 December 2026, because Saturday's $40,833 "
    "liquidation flush and an RSI near 15 leave shorts crowded into Monday, "
    "so covering lifts BTC about 6% from $44,200 without needing fresh spot demand."
)


def main() -> None:
    # Gate: one UTF-8 text, 1-280 characters, not only whitespace.
    assert CALL.strip() and 1 <= len(CALL) <= 280
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
