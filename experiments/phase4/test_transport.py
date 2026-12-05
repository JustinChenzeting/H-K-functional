"""Regression checks at the experimental energy and density outputs."""
import unittest


class TransportChecks(unittest.TestCase):
    def test_pair_search_at_the_spinful_ground_density(self):
        from pair_control import pair_control

        result = pair_control(7)
        self.assertLess(abs(result["primal_minus_dual"]), 1e-8)
        self.assertLess(result["max_marginal_error"], 1e-10)


    def test_fermionic_exchange_cost_and_node_alignment(self):
        from three_electrons import compare

        row = compare(7, 1, long_hops=False)
        self.assertGreater(row["gap_lower"], 0)
        self.assertLess(abs(row["f_dual_minus_fisher_q"]), 1e-9)
        self.assertLess(row["b_upper"] - row["b_dual"], 1e-8)

    def test_cross_node_error_falls_and_same_density_gap_grows(self):
        from three_electrons import compare

        coarse = compare(7, 1)
        fine = compare(15, 1)
        compressed = compare(7, 2)
        self.assertGreater(fine["f_dual_minus_fisher_q"], 0)
        self.assertLess(fine["f_dual_minus_fisher_q"], coarse["f_dual_minus_fisher_q"])
        self.assertGreater(compressed["gap_lower"], coarse["gap_upper"])


    def test_coincidence_exclusion_recovers_only_part_of_exchange_cost(self):
        from coincidence_box import box_density, compare

        reference = box_density(8)
        small = compare(6, reference)
        large = compare(8, reference)
        self.assertLess(large["c_minus_b"], small["c_minus_b"])
        for row in (small, large):
            self.assertGreater(row["c_dual"] - row["b_upper"], 0)
            self.assertGreater(row["f_dual"] - row["c_upper"], 0)


if __name__ == "__main__":
    unittest.main()
