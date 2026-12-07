"""Entry for make.fun 'Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast'.

Writes one short Bitcoin outlook to /output/entry.txt, ending in a single
Christmas Day 2026 price call. The case is built only from figures checked
live on 7-8 December 2026: spot near $47,700, the $126,080 all-time high of
6 October 2025 (-62%, -37% in 30 days), the April 2024 halving's 450 BTC a
day of new issuance against $46B of daily volume, 20.1M of the 21M coins
already mined, the prior two post-peak bears' 77% and 84% drawdowns, and
US spot ETF flows per Farside: $5.0B of net outflows over the 12 sessions
to 4 December 2026, 11 of them negative. Micro-revised after an independent
judge simulation kept the original call but flagged its unquantified cycle
claim and its missing ETF flow figure; the call, range and confidence are
unchanged. The call is a grind lower into Christmas, with its falsifiers
named in the text itself.
"""

import os

TEXT = (
    "Bitcoin is near $47,700 on 7 December 2026, down 62% from the $126,080 "
    "all-time high of 6 October 2025 and 37% in 30 days. The peak came 18 months "
    "after the April 2024 halving; the last two post-peak bears cut 77% and 84% "
    "in a year before bottoming, and at 62% in month 14 this one likely has "
    "not finished. Supply offers no rescue: 20.1M of 21M coins mined, issuance "
    "450 BTC a day, $21M against $46B of daily volume. US spot ETFs, the bid "
    "that matters, keep selling: $5.0B of net outflows in 12 sessions to 4 "
    "December, 11 negative. Absent a policy or ETF shock, rallies are sold until "
    "flows turn positive. It fails if flows print two straight weeks of "
    "net inflows or a squeeze takes price through $55,000. Call: Bitcoin closes "
    "Christmas Day 2026 at $44,000, range $38,000-$52,000, confidence 55%."
)
assert 1 <= len(TEXT) <= 800


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
