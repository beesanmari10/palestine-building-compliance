import unittest

from rules_data import RULES
from engine import (
    check_rule,
    check_design,
    find_missing_parameters,
    build_report
)


class TestComplianceEngine(unittest.TestCase):

    def test_rule_limits(self):

        expected = {
            "residential_a": [36, 180, 5, 18, 5, 5, 4, 10],
            "residential_b": [42, 210, 5, 18, 5, 4, 3, 10],
            "residential_c": [48, 240, 5, 18, 4, 4, 3, 10],
            "residential_d": [52, 260, 5, 15, 3, 3, 3, 10],
        }

        parameters = [
            "max_coverage_pct",
            "max_floor_area_ratio_pct",
            "max_floors",
            "max_height_m",
            "min_front_setback_m",
            "min_rear_setback_m",
            "min_side_setback_m",
            "min_garden_pct",
        ]

        for zone, limits in expected.items():

            for parameter, limit in zip(parameters, limits):

                with self.subTest(zone=zone, parameter=parameter):

                    self.assertEqual(
                        RULES[zone]["rules"][parameter]["limit"],
                        limit
                    )

    def test_boundary_conditions(self):

        for zone, data in RULES.items():

            for parameter, rule in data["rules"].items():

                with self.subTest(zone=zone, parameter=parameter):

                    limit = rule["limit"]

                    exact = check_rule(zone, parameter, limit)
                    below = check_rule(zone, parameter, limit - 1)
                    above = check_rule(zone, parameter, limit + 1)

                    self.assertTrue(exact["passed"])
                    self.assertEqual(exact["margin"], 0)

                    if rule["type"] == "max":
                        self.assertTrue(below["passed"])
                        self.assertFalse(above["passed"])
                        self.assertEqual(below["margin"], 1)
                        self.assertEqual(above["margin"], -1)

                    else:
                        self.assertFalse(below["passed"])
                        self.assertTrue(above["passed"])
                        self.assertEqual(below["margin"], -1)
                        self.assertEqual(above["margin"], 1)

    def test_non_compliant_design(self):

        design = {
            "max_coverage_pct": 40,
            "max_floor_area_ratio_pct": 200,
            "max_floors": 5,
            "max_height_m": 19,
            "min_front_setback_m": 5,
            "min_rear_setback_m": 3,
            "min_side_setback_m": 3,
            "min_garden_pct": 12,
        }

        results = check_design("residential_b", design)

        violations = {
            parameter
            for parameter, result in results.items()
            if not result["passed"]
        }

        self.assertEqual(
            violations,
            {"max_height_m", "min_rear_setback_m"}
        )

        self.assertEqual(
            find_missing_parameters("residential_b", design),
            []
        )

    def test_compliant_design(self):

        for zone, data in RULES.items():

            design = {
                parameter: rule["limit"]
                for parameter, rule in data["rules"].items()
            }

            results = check_design(zone, design)

            for result in results.values():
                self.assertTrue(result["passed"])

            self.assertEqual(
                find_missing_parameters(zone, design),
                []
            )

    def test_missing_parameters(self):

        design = {"max_height_m": 17}

        missing = find_missing_parameters(
            "residential_b", design
        )

        self.assertEqual(len(missing), 7)
        self.assertNotIn("max_height_m", missing)

    def test_empty_design(self):

        results = check_design("residential_a", {})
        missing = find_missing_parameters("residential_a", {})

        self.assertEqual(results, {})
        self.assertEqual(len(missing), 8)

        report = build_report("residential_a", {})

        self.assertIn("NOT CHECKED", report)
        self.assertNotIn(
            "Result: COMPLIANT with all rules checked",
            report
        )


if __name__ == "__main__":
    unittest.main()