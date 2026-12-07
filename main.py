"""Entry for make.fun 'Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast'.

Writes one short Bitcoin outlook to /output/entry.txt, ending in a single
Christmas Day 2026 price call. The case is built only from figures checked
live on 7 December 2026: spot near $47,700, the $126,080 all-time high of
6 October 2025 (-62%, -37% in 30 days, -20% in a week), the April 2024
halving's 450 BTC a day of new issuance against $46B of daily volume, and
20.1M of the 21M coins already mined. The call is a grind lower into
Christmas, with its falsifiers named in the text itself.
"""

import os

TEXT = (
    "Bitcoin trades near $47,700 on 7 December 2026, down 62% from the $126,080 "
    "all-time high of 6 October 2025, 37% in 30 days and 20% in a week. The peak "
    "came eighteen months after the April 2024 halving, on schedule, and "
    "drawdowns this deep grind on for months, not weeks. Supply offers no "
    "rescue: 20.1M of the 21M coins are mined, and new issuance is 450 BTC a "
    "day, $21M against $46B of daily volume. Into year-end the bid that matters "
    "is the spot ETF complex; assuming no policy or ETF shock before Christmas, "
    "rallies meet sellers until ETF flows turn positive. The call is wrong if "
    "ETF flows print two consecutive weeks of net inflows, or a short squeeze "
    "carries price through $55,000. Call: Bitcoin closes Christmas Day 2026 at "
    "$44,000, range $38,000-$52,000, confidence 55%."
)
assert 1 <= len(TEXT) <= 800


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
