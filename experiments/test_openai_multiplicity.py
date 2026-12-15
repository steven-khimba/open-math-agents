"""Regression tests for the #1052 multiplicity graph integration."""

import unittest

import upn
from OpenAIMultiplicity import (
    closed_component_filter,
    exact_closed_graph_report,
    quotient_witness_transfer,
)
from openai_multiplicity_graph import (
    audit_saved_h2_survivors,
    h2_source_graph_report,
    verify_base_scripts,
)


class OpenAIMultiplicityGraphTests(unittest.TestCase):
    def test_base_cascade_scripts_match_fork_commit(self) -> None:
        self.assertEqual(set(verify_base_scripts()), {"upn.py", "h2_cascade.py"})

    def test_all_odd_lengths_from_thirteen_cover_small_base(self) -> None:
        row = closed_component_filter(3, 13, (398581,))
        whole = next(x for x in row["obligations"] if x["kind"] == "whole")
        self.assertTrue(whole["result"].certified)

    def test_lte_detects_nontransfer(self) -> None:
        result = quotient_witness_transfer(67, 1, 17, 17**2, 17)
        self.assertEqual(result["quotient_valuation"], 1)
        self.assertEqual(result["full_successor_valuation"], 3)
        self.assertFalse(result["survives_low"])

    def test_structural_two_prevents_false_exclusion(self) -> None:
        self.assertTrue(closed_component_filter(5, 4, (313,))["allowed"])

    def test_three_power_nineteen_is_integrated(self) -> None:
        report = h2_source_graph_report(3, 19)
        self.assertFalse(report["cascade_bad"])
        self.assertTrue(report["restriction"]["certified"])
        witnesses = report["restriction"]["acceptable_witnesses"]
        self.assertEqual(tuple(row[:3] for row in witnesses), (
            (2, 2, 0), (2851, 1, 1), (101917, 1, 1),
        ))
        whole = next(
            row for row in report["restriction"]["quotient_obligations"]
            if row["kind"] == "whole"
        )
        self.assertEqual(whole["result"].witnesses, ((2851, 1), (101917, 1)))

    def test_complete_known_graphs_include_binary_rows(self) -> None:
        certified_binary_rows = 0
        for number in upn.KNOWN_UPNS:
            report = exact_closed_graph_report(upn.factorization(number))
            self.assertTrue(report["closed"])
            self.assertTrue(report["conservation_ok"])
            self.assertFalse(report["excluded_by_multiplicity"])
            certified_binary_rows += sum(
                row["component"][0] == 2 for row in report["theorem_rows"]
            )
        self.assertEqual(certified_binary_rows, 2)

    def test_partial_graph_is_unresolved_not_excluded(self) -> None:
        # The binary row alone would reject an isolated exponent-three 257,
        # but the supplied component ledger omits several successor targets.
        report = exact_closed_graph_report({2: 8, 257: 3})
        self.assertFalse(report["closed"])
        self.assertIsNone(report["allowed"])
        self.assertFalse(report["excluded_by_multiplicity"])
        binary = next(
            row for row in report["theorem_rows"] if row["component"] == (2, 8)
        )
        self.assertFalse(binary["allowed"])

    def test_all_saved_h2_survivors_through_eighteen(self) -> None:
        reports = audit_saved_h2_survivors(18)
        self.assertEqual(len(reports), 11)
        self.assertEqual(
            sum(row["restriction"]["certified"] for row in reports), 9
        )
        self.assertEqual(
            sum(
                any(
                    obligation["result"].certified
                    for obligation in row["restriction"]["quotient_obligations"]
                )
                for row in reports
            ),
            1,
        )


if __name__ == "__main__":
    unittest.main()
