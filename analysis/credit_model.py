"""R12: deterministic 36-month credit scenarios, not an empirical PD estimate."""

import argparse
import math
from typing import NamedTuple

LOAN = 15_000.0  # R19 design
FEE = 0.005 * LOAN  # C-05; platform origination revenue
MONTHS = 36  # R19 design
FUNDING = 0.0864  # Assumption: use E-25 comparison rate as funding proxy
PRICE_2X = 2 * FUNDING  # E-25/E-29 heuristic, not a legal ceiling finding
RESIDUAL = 0.55 * LOAN  # C-01 modelled account residual; not lender recovery (C-08)
LGDS = (0.30, 0.45, 0.60, 0.75, 0.90)  # scenarios, not observations
BARS = (0.0, 0.25, 0.50, 0.75, 1.0)  # E-14 legal scenario; prevalence unknown
CAC, FIXED = 250, 18_000_000  # R19 assumptions
CAPITAL_RATIO = 0.75 * 0.08  # V-07 unverified risk weight x illustrative capital ratio
VALUE = 100_000_000  # brief target; revenue multiples below are assumptions


class Cohort(NamedTuple):
    revenue: float
    loss: float
    funding: float
    balance_years: float

    @property
    def funded_margin(self):
        return self.revenue - self.loss - self.funding


def monthly_hazard(event_probability, months):
    return 1 - (1 - event_probability) ** (1 / months)


def cohort(pd36, rate, lgd, claim_bar, collateral=False):
    hazard = monthly_hazard(pd36, MONTHS)
    survival = 1.0
    balance_months = loss = 0.0
    for month in range(MONTHS):
        # Mid-month default convention and straight-line principal amortisation.
        ead = LOAN * (1 - (month + 0.5) / MONTHS)
        defaults = survival * hazard
        balance_months += (survival - defaults / 2) * ead
        # LGD is net before the bar. Don't add hypothetical collateral twice.
        protected = min(RESIDUAL, (1 - lgd) * ead) if collateral else 0.0
        loss += defaults * ((1 - claim_bar) * lgd * ead + claim_bar * (ead - protected))
        survival -= defaults
    balance_years = balance_months / 12
    return Cohort(FEE + rate * balance_years, loss, FUNDING * balance_years, balance_years)


def break_even_pd(rate, lgd, bar, *, funded=False, collateral=False):
    lo, hi = 0.0, 1.0

    def margin(pd):
        c = cohort(pd, rate, lgd, bar, collateral)
        return c.funded_margin if funded else c.revenue - c.loss

    if margin(lo) < 0:
        return None
    if margin(hi) >= 0:
        return hi
    for _ in range(50):
        mid = (lo + hi) / 2
        if margin(mid) >= 0:
            lo = mid
        else:
            hi = mid
    return lo


def max_lgd_2x(pd, funded=False):
    # Unbarred losses are linear in LGD; equality may not occur inside [0, 1].
    c = cohort(pd, PRICE_2X, 1, 0)
    budget = c.revenue - (c.funding if funded else 0)
    return min(1.0, budget / c.loss) if c.loss else 1.0


def valuation_row(target, per_loan, platform=False):
    revenue = FEE if platform else per_loan.revenue
    count = math.ceil(target / revenue)
    # In a steady state, annual originations times lifetime balance-years = book.
    book = count * per_loan.balance_years
    contribution = FEE - CAC if platform else per_loan.funded_margin - CAC
    result = count * contribution - (0 if platform else FIXED)
    return (f"{count:>8,d} {count * LOAN / 1e6:>10,.2f} {book / 1e6:>9,.2f} "
            f"{book * CAPITAL_RATIO / 1e6:>10,.2f} {result / 1e6:>11,.2f}")


def pct(value):
    return '  n/a ' if value is None else f'{value:6.2%}'


def probability(value):
    number = float(value)
    if not 0 <= number <= 1:
        raise argparse.ArgumentTypeError('use a fraction between 0 and 1')
    return number


def self_check():
    c = cohort(0, PRICE_2X, 0.45, 1)
    assert c.loss == 0 and math.isclose(c.revenue, 3963) and c.balance_years == 22_500
    certain = cohort(1, PRICE_2X, 0.45, 1)
    assert math.isclose(certain.loss, LOAN * (1 - 0.5 / MONTHS))
    assert cohort(1, PRICE_2X, 0.45, 1, True).loss < certain.loss
    pd = break_even_pd(PRICE_2X, 0.45, 0, funded=True)
    assert abs(cohort(pd, PRICE_2X, 0.45, 0).funded_margin) < 1e-8
    assert math.isclose((1 - monthly_hazard(0.89, 12)) ** 36, 0.11 ** 3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rate', type=probability, default=PRICE_2X, help='annual rate as a fraction')
    parser.add_argument('--claim-bar', type=probability, help='add this share to the default grid')
    parser.add_argument('--pd36', type=probability, help='add a 36-month PD scenario')
    args = parser.parse_args()
    self_check()
    rate = args.rate
    bars = sorted(set((*BARS, args.claim_bar))) if args.claim_bar is not None else BARS
    anchors = [('IE-CBI loss proxy (E-27)', 0.75), ('FR-AMF loss proxy (E-27)', 0.89),
               ('close-out proxy (C-01)', 1 - (1 - 0.89) ** 3)]
    if args.pd36 is not None:
        anchors.append(('user scenario', args.pd36))

    print(f'R12 | rate {rate:.2%} | EUR {LOAN:,.0f} | fee EUR {FEE:.0f} | {MONTHS} months')
    print('Rows are stress proxies, not observed loan defaults. EUR per originated loan.')
    for name, pd in anchors:
        print(f'\n{name} | monthly hazard {monthly_hazard(pd, MONTHS):.2%} | PD36 {pd:.2%}')
        print('   LGD    bar    revenue         EL      EL/R   BE PD  funded BE   funded net')
        for lgd in LGDS:
            for bar in bars:
                c = cohort(pd, rate, lgd, bar)
                gross_be = break_even_pd(rate, lgd, bar)
                funded_be = break_even_pd(rate, lgd, bar, funded=True)
                print(f'{lgd:6.0%} {bar:6.0%} {c.revenue:10,.2f} {c.loss:10,.2f} '
                      f'{c.loss / c.revenue:9.2%} {pct(gross_be):>7} '
                      f'{pct(funded_be):>10} {c.funded_margin:12,.2f}')
        covering = sum(cohort(pd, rate, lgd, bar).funded_margin >= 0
                       for lgd in LGDS for bar in bars)
        print(f'Funded non-negative: {covering}/{len(LGDS) * len(bars)}; '
              f'2x unbarred LGD max: {max_lgd_2x(pd):.2%} gross, '
              f'{max_lgd_2x(pd, funded=True):.2%} funded')
        c = cohort(pd, rate, 0.45, 1, collateral=True)
        print(f'Hypothetical protected EUR {RESIDUAL:,.0f}, LGD 45%, bar 100%: '
              f'EL {c.loss:,.2f}, funded net {c.funded_margin:,.2f}')

    print('\nEUR 100m value | annual steady-state volumes | capital proxy at lender')
    print('case          mult   rev EURm    loans   new EURm book EURm  cap EURm result EURm')
    base_pd = 0.89  # FR-AMF stress scenario, not an observed PD
    for case, pd, platform in [('combined PD89', base_pd, False), ('combined PD0', 0, False),
                               ('platform fee', base_pd, True)]:
        c = cohort(pd, rate, 0.45, 0)
        for multiple in (3, 5):
            target = VALUE / multiple
            print(f'{case:13s} {multiple:>3}x {target / 1e6:10.2f} '
                  f'{valuation_row(target, c, platform)}')
    # At 2x, 8.64% funding takes half of interest. With CAC > half the fee,
    # contribution as a share of revenue peaks at PD=0 even if EL is waived.
    best = cohort(0, PRICE_2X, 0.45, 0)
    best_share = (best.funded_margin - CAC) / best.revenue
    print(f'Best 2x contribution before fixed costs: {best_share:.2%} of revenue; '
          f'EUR {VALUE / 3 * best_share:,.0f} at 3x, '
          f'EUR {VALUE / 5 * best_share:,.0f} at 5x')
    print(f'2x fixed-cost hurdle: EUR {FIXED:,.0f}; minimum revenue even at PD0: '
          f'EUR {FIXED / best_share:,.0f}')
    print('No viable PD at the 2x price and EUR 20m-33.33m revenue with R19 costs.')
    print('All internal checks passed.')


if __name__ == '__main__':
    main()
