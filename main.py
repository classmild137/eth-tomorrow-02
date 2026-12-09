"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one call to /output/entry.txt: a single sharp ETH call for the
next trading day (Dec 10, 2026), stating a direction, one specific
checkable catalyst, and one exact invalidation price. Python 3.13,
standard library only, no network, no files besides its own source.
The call is baked in as a constant, chosen from market research done
at build time (2026-12-09, ~00:15 UTC), and the output is identical
on every run.

Research at build time (verified 2026-12-09, sources: CoinCentral,
CoinStats, Gate, Coinotag, Investizo):
  * ETH trading ~$1,435, up ~15% from the weekend low of $1,247.16
    (Dec 5) after touching $1,500 on Dec 7, then slipping back.
  * RSI 28.56 (oversold), MACD still negative; ETH ~50% below its
    September highs near $2,800 and below the Bollinger midpoint
    $1,606.48. The rebound is widely described as a short squeeze,
    not a trend change.
  * US spot Ether ETFs: net outflows for 10 consecutive weeks,
    ~$3.4B since late September; $365M out in the week to Dec 4.
  * The December selloff was triggered by post-quantum cryptography
    concerns (NSA/White House push Dec 2-3; Ethereum Foundation
    declared the BN254 curve insecure Dec 6).
  * Next trading day (Dec 10) brings the one event that decides the
    tape: US November CPI is due Dec 10. A hot print kills hopes of
    a December Fed cut (Fed decision itself lands Dec 9, 19:00 UTC).
  * Levels: $1,476 is the named resistance (a break above it flips
    the near-term lean); $1,416.83 is the Dec 7 low, $1,380 sits just
    below it as the next downside target.

The call: down toward $1,380 on a hot November CPI. One direction,
one catalyst (CPI, Dec 10), one exact invalidation price ($1,476) --
no range, no hedge, no second side.
"""

import os

# The entry call. Two sentences, one direction, one catalyst, one
# exact invalidation price. 177 characters (gate allows 1-240).
ENTRY = (
    "ETH falls toward $1,380 tomorrow: November CPI prints hot on "
    "Dec 10, killing hopes of a December Fed cut and reviving the "
    "post-quantum selloff. Wrong if ETH trades above $1,476."
)


def main():
    # Gate: entry.txt must be 1-240 chars of UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 240, f"call is {len(ENTRY)} chars, over the 240 cap"
    assert ENTRY.strip(), "call must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
