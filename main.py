"""Bitcoin closing-price call for 7 December (Binance BTC/USDT daily close).

Writes the call to /output/entry.txt and prints it. The gate requires
UTF-8 text of 1-240 characters, not only whitespace; this text is 167.
Price basis (checked 2026-12-06 ~04:50 CST): BTC crashed from a Dec 4
close of $45,500 to a Dec 5 low of $40,832.87 and was trading near
$43,400, driven by quantum-computing fears; the call looks for dip
buyers to hold the $42,000 Dec 4 low into the Dec 7 close.
"""

import os

TEXT = 'Bitcoin closes December 7 at $43,927 as dip buyers defend the $42,000 December 4 low while the quantum-computing sell-off loses momentum below the $45,500 prior close.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    pass
print(TEXT)
