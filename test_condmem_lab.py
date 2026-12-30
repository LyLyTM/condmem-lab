import unittest
from fractions import Fraction as F

import condmem_lab as c


class TestCondmem(unittest.TestCase):
    def test_zero_of_ten_bound(self):
        self.assertAlmostEqual(c.zero_event_upper_bound(10), 0.25887, places=4)

    def test_zero_of_four_bound(self):
        self.assertAlmostEqual(c.zero_event_upper_bound(4), 0.52713, places=4)

    def test_four_of_four_lower(self):
        self.assertAlmostEqual(c.all_event_lower_bound(4), 0.47287, places=4)

    def test_final_row_removed_pp(self):
        self.assertEqual(c.final_row_removed_pp(), F(3, 10))

    def test_final_row_share(self):
        self.assertEqual(c.final_row_removed_share(), F(3, 951))

    def test_whole_vs_final_ratio(self):
        self.assertEqual(c.whole_vs_final_pp_ratio(), F(317))

    def test_removal_residual(self):
        self.assertEqual(c.residual_after_removal_pp(c.REMOVAL_PP[0]), F(17, 10))
        self.assertEqual(c.residual_after_removal_pp(c.REMOVAL_PP[1]), F(0))

    def test_removal_width(self):
        self.assertEqual(c.REMOVAL_PP[1] - c.REMOVAL_PP[0], F(17, 10))

    def test_exclusive_hit_rate(self):
        self.assertEqual(c.exclusive_hit_rate(), F(1, 1024))

    def test_wilson_one_in_1024(self):
        lo, hi = c.wilson_interval(1, 1024)
        self.assertAlmostEqual(lo, 0.000172, places=5)
        self.assertAlmostEqual(hi, 0.005511, places=5)

    def test_ppl_nats(self):
        self.assertAlmostEqual(c.ppl_rise_to_nats(c.NATIVE_BYPASS_PPL_RISE),
                               0.19466, places=4)
        self.assertAlmostEqual(c.ppl_rise_to_nats(c.CLEAN_PPL_RISE_410M),
                               0.07696, places=4)

    def test_bypass_vs_damage_ratio(self):
        self.assertEqual(c.NATIVE_BYPASS_PPL_RISE / c.CLEAN_PPL_RISE_410M,
                         F(2149, 800))
        self.assertEqual(c.NATIVE_BYPASS_PPL_RISE / c.CLEAN_PPL_RISE_14B,
                         F(2149, 710))

    def test_durability_rule_of_three(self):
        self.assertEqual(c.durability_rule_of_three(), F(3, 512))

    def test_shared_fraction(self):
        self.assertEqual(c.shared_fraction(8), F(1, 2))
        self.assertEqual(c.shared_fraction(24), F(1, 4))

    def test_model_span(self):
        self.assertEqual(c.model_size_span(), F(1500, 388))

    def test_leakage_toy(self):
        # Row-confined regime: removal 98.3 of a 100-point baseline.
        self.assertEqual(c.implied_addressed_share(F(100), F(17, 10)),
                         F(983, 1000))


if __name__ == "__main__":
    unittest.main()
