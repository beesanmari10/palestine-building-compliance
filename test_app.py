import unittest
from app import app


class TestWebApp(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_homepage(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("CodeForm", response.get_data(as_text=True))

    def test_non_compliant_submission(self):

        response = self.client.post("/", data={
            "zone": "residential_b",
            "max_coverage_pct": "40",
            "max_floor_area_ratio_pct": "200",
            "max_floors": "5",
            "max_height_m": "19",
            "min_front_setback_m": "5",
            "min_rear_setback_m": "3",
            "min_side_setback_m": "3",
            "min_garden_pct": "12",
        })

        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("غير مطابق للاشتراطات المفحوصة", html)
        self.assertIn("<strong>6</strong>", html)
        self.assertIn("<strong>2</strong>", html)

    def test_compliant_submission(self):

        response = self.client.post("/", data={
            "zone": "residential_b",
            "max_coverage_pct": "42",
            "max_floor_area_ratio_pct": "210",
            "max_floors": "5",
            "max_height_m": "18",
            "min_front_setback_m": "5",
            "min_rear_setback_m": "4",
            "min_side_setback_m": "3",
            "min_garden_pct": "10",
        })

        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "مطابق للاشتراطات الأساسية المفحوصة", html
        )
        self.assertIn("<strong>8</strong>", html)

    def test_incomplete_submission(self):

        response = self.client.post("/", data={
            "zone": "residential_b",
            "max_height_m": "17",
        })

        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("الفحص غير مكتمل", html)
        self.assertIn("<strong>7</strong>", html)

    def test_empty_submission(self):

        response = self.client.post("/", data={
            "zone": "residential_a",
        })

        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("الفحص غير مكتمل", html)
        self.assertIn("<strong>8</strong>", html)

    def test_invalid_zone(self):

        response = self.client.post("/", data={
            "zone": "invalid_zone",
            "max_height_m": "17",
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "تصنيف منطقة السكن غير صالح",
            response.get_data(as_text=True)
        )

    def test_invalid_values(self):

        invalid_cases = [
            ("max_height_m", "-5"),
            ("max_height_m", "abc"),
            ("max_height_m", "nan"),
            ("max_height_m", "inf"),
            ("max_floors", "3.5"),
        ]

        for parameter, value in invalid_cases:

            with self.subTest(parameter=parameter, value=value):

                response = self.client.post("/", data={
                    "zone": "residential_a",
                    parameter: value,
                })

                self.assertEqual(response.status_code, 200)

                self.assertIn(
                    "يرجى التأكد من صحة القيم المدخلة",
                    response.get_data(as_text=True)
                )

    def test_preserved_input(self):

        response = self.client.post("/", data={
            "zone": "residential_c",
            "max_height_m": "17",
        })

        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn('value="17"', html)


if __name__ == "__main__":
    unittest.main()