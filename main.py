#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Entry for make.fun competition
u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.

The program writes one short line to /output/entry.txt: a single exact
Bitcoin USD price for Friday 18 December 2026 plus the single sharpest
reason behind it. No network access: the call is fixed in this file,
researched at build time (Sunday 13 December 2026, ~01:56 UTC).

Research basis, all checked live before the number was set:
- Spot BTC traded ~$47,700-$48,100 on 13 Dec 2026, up ~+11% over the
  prior 7 days, recovering from a ~$40,900 low on 5 Dec and the 10 Dec
  flush to ~$46,700. The tape is healing, not breaking.
- U.S. spot Bitcoin ETFs took in a net $571M in the week ending
  11 Dec 2026 -- the first inflow week since the week ending 23 Oct --
  ending a six-week outflow streak that had drained ~$7.78B
  (SoSoValue data via The Block). Fidelity's FBTC led with ~$606M.
- The Dec 9 Fed hike (+25bp, to 4.00%-4.25%) is already in the price;
  the flow turn, not the hike, is the marginal buyer into Friday.
- The number: $49,250. About +3% above the 13 Dec print -- a
  continuation of the recovery week, still below the 10 Dec breakdown
  level near $50,400. One exact figure, no range, no direction-only
  call, no hype.
"""

import os
import sys

ENTRY = (
    "Bitcoin prints $49,250 on Friday 18 December, carried by the $571M "
    "spot-ETF inflow week to 11 Dec that ended six weeks of $7.78B outflows."
)

MAX_CHARS = 160


def main() -> int:
    line = ENTRY.strip()
    if not (1 <= len(line) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}",
              file=sys.stderr)
        return 1
    if "\n" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Exactly one comma-formatted price figure: the rules reward one exact
    # Bitcoin USD number, and a second price (a range) would lose to it.
    # The reason's flow figures ($571M, $7.78B) are not prices, so they do
    # not count here.
    import re
    if len(re.findall(r"\$\d{1,3}(?:,\d{3})+", line)) != 1:
        print("entry must carry exactly one exact price figure",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
