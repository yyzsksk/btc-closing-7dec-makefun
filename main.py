"""Bitcoin Closing Price on 7 December.

Writes one short price call to /output/entry.txt: one exact
Binance BTC/USDT daily close for 7 December 2026, plus one
sentence of concrete reasoning. Deterministic: the same line is
written on every run.

The call: $43,719, a flat hold just above the 5 December close
of $43,537. The reasoning names the two checkable levels that
bracket it — the 5 December capitulation low of $40,833, which
held after $4.34B of liquidations flushed leveraged longs, and
Friday's $45,500 close, which the bounce cannot reclaim while
spot ETFs have shed $5.24B over 13 straight sessions.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin closes 7 December at $43,719: the $40,833 low holds, "
    "but $5.24B of ETF outflows in 13 sessions cap the bounce "
    "under Friday's $45,500 close."
)


# The two halves of the call, in order: the price and date, then
# the single sentence of reasoning. Keeping them separate makes
# the required shape explicit — one exact price, one sentence.
PARTS = (
    "Bitcoin closes 7 December at $43,719:",
    "the $40,833 low holds, but $5.24B of ETF outflows in 13 "
    "sessions cap the bounce under Friday's $45,500 close.",
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240
    # characters, not only white space, a single line.
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY, ENTRY
    assert " ".join(PARTS) == ENTRY, "parts must build the entry"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
