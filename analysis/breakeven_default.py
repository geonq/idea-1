"""Break-even default rate for a consumer loan, exact annuity arithmetic.

Run: python analysis/breakeven_default.py
"""
L = 15_000.0
N = 36
FEE = 0.005 * L
PRICES = {
    "peer (comparison) 8.64 % p.a.": 0.0864,
    "ceiling 17.28 % p.a.": 0.1728,
    "p = 1 required 32.50 % p.a.": 0.3250,
    "deposit funding 2.44 % p.a.": 0.0244,
}
for ldg_name, lgd in (("LGD 30 %", 0.30), ("LGD 45 %", 0.45), ("LGD 60 %", 0.60)):
    print(ldg_name)
    for name, r in PRICES.items():
        i = r / 12
        pmt = L * i / (1 - (1 + i) ** -N)
        interest = pmt * N - L
        d = (FEE + interest) / (lgd * L + interest)
        print(f"  {name:32s} interest {interest:8.2f}  break-even d {d*100:5.1f} %")
