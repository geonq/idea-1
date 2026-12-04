"""Tests for the phase-3 prototype: the invariants the simulation must hold."""

import random
import unittest

from credit_sim import (
    BASE_PD36,
    COMPARISON_RATE,
    DOSSIER_PD36,
    LOAN,
    PRICE_CEILING_2X,
    SIGMA_SHARES,
    annuity_payment,
    approve,
    run,
    simulate_customer,
)


class AffordabilityTest(unittest.TestCase):
    def test_over_indebted_customer_is_declined(self):
        customer = {"income": 1500, "obligations": 900, "capital": 0,
                    "knowledge": 90}
        self.assertFalse(approve(customer, PRICE_CEILING_2X)[0])

    def test_no_capital_customer_can_be_approved(self):
        customer = {"income": 4500, "obligations": 0, "capital": 0,
                    "knowledge": 90}
        self.assertTrue(approve(customer, PRICE_CEILING_2X)[0])

    def test_low_knowledge_is_declined_by_the_design(self):
        customer = {"income": 4500, "obligations": 0, "capital": 0.25 * LOAN,
                    "knowledge": 10}
        self.assertFalse(approve(customer, PRICE_CEILING_2X)[0])


class CloseOutTest(unittest.TestCase):
    def test_close_out_never_creates_negative_equity_or_debt(self):
        customer = {"income": 4500, "obligations": 0, "capital": 0.25 * LOAN,
                    "knowledge": 90}
        for seed in range(50):
            result = simulate_customer(
                customer, PRICE_CEILING_2X, 1.5, random.Random(seed)
            )
            self.assertGreaterEqual(result["loss"], 0.0)
            self.assertGreaterEqual(result["residual"], 0.0)
            self.assertLessEqual(result["residual"], LOAN * 2)

    def test_violent_volatility_closes_the_account(self):
        customer = {"income": 4500, "obligations": 0, "capital": 0.25 * LOAN,
                    "knowledge": 90}
        result = simulate_customer(
            customer, PRICE_CEILING_2X, 3.0, random.Random(1)
        )
        self.assertTrue(result["closed_out"])


class EconomicsTest(unittest.TestCase):
    def test_seed_makes_the_run_reproducible(self):
        first = run(PRICE_CEILING_2X, SIGMA_SHARES, 400, 7)
        second = run(PRICE_CEILING_2X, SIGMA_SHARES, 400, 7)
        self.assertEqual(first, second)
        other = run(PRICE_CEILING_2X, SIGMA_SHARES, 400, 8)
        self.assertNotEqual(first, other)

    def test_dossier_default_proxy_inverts_the_sign(self):
        cheap_pool = run(COMPARISON_RATE, SIGMA_SHARES, 800, 7)
        dossier_pool = run(COMPARISON_RATE, SIGMA_SHARES, 800, 7,
                           pd36=DOSSIER_PD36)
        self.assertGreater(cheap_pool["funded_margin_per_approved"], 0)
        self.assertLess(dossier_pool["funded_margin_per_approved"], 0)

    def test_zero_rate_annuity_is_principal_over_months(self):
        self.assertAlmostEqual(annuity_payment(0.0, 1200, 12), 100.0)

    def test_break_even_default_rate_is_between_the_two_pools(self):
        negative_at = None
        for pd36 in (0.3, 0.4, 0.5, 0.6, 0.7):
            result = run(PRICE_CEILING_2X, SIGMA_SHARES, 800, 7, pd36=pd36)
            if result["funded_margin_per_approved"] < 0:
                negative_at = pd36
                break
        self.assertIsNotNone(negative_at)
        self.assertLess(negative_at, 0.82)


if __name__ == "__main__":
    unittest.main()
