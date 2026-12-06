#!/usr/bin/env python3
"""Entry program for "Bitcoin Price Tomorrow: One Number, One Reason"
(make.fun competition u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

Writes one exact Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on 7 December 2026, plus one sentence of reasoning
(203 characters, limit 280), to /output/entry.txt.
Run: python3 main.py
"""

import os

LINE = "$44,150 at the Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026, because dip-buyers defended the $41,000-$43,000 zone after the 5 December flush to $40,833 and the bounce has room to breathe."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
