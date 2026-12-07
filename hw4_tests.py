import unittest

from data import CountyDemographics
import hw4


class TestGetFieldValue(unittest.TestCase):

    def setUp(self):
        self.county = CountyDemographics(
            {"Percent 65 and Older": 10.0},
            "Test County",
            {
                "Bachelor's Degree or Higher": 45.5,
                "High School or Higher": 88.0
            },
            {
                "Asian Alone": 12.5,
                "White Alone": 70.0
            },
            {"Persons Below Poverty Level": 9.25},
            {"2014 Population": 1000},
            "CA"
        )

    def test_education_field(self):
        value = hw4.get_field_value(
            self.county,
            "Education.Bachelor's Degree or Higher"
        )
        self.assertAlmostEqual(value, 45.5)

    def test_second_education_field(self):
        value = hw4.get_field_value(
            self.county,
            "Education.High School or Higher"
        )
        self.assertAlmostEqual(value, 88.0)

    def test_ethnicity_field(self):
        value = hw4.get_field_value(
            self.county,
            "Ethnicities.Asian Alone"
        )
        self.assertAlmostEqual(value, 12.5)

    def test_income_field(self):
        value = hw4.get_field_value(
            self.county,
            "Income.Persons Below Poverty Level"
        )
        self.assertAlmostEqual(value, 9.25)

    def test_unsupported_field_raises_error(self):
        with self.assertRaises(ValueError):
            hw4.get_field_value(self.county, "Population.Not Real")


class TestParseOperation(unittest.TestCase):

    def test_blank_line(self):
        self.assertIsNone(hw4.parse_operation("   "))

    def test_display(self):
        self.assertEqual(hw4.parse_operation("display"), ("display",))

    def test_filter_state(self):
        self.assertEqual(
            hw4.parse_operation("filter-state: CA"),
            ("filter-state", "CA")
        )

    def test_filter_gt(self):
        result = hw4.parse_operation(
            "filter-gt:Education.High School or Higher:80"
        )
        self.assertEqual(result[0], "filter-gt")
        self.assertEqual(result[1], "Education.High School or Higher")
        self.assertAlmostEqual(result[2], 80.0)

    def test_population(self):
        self.assertEqual(
            hw4.parse_operation(
                "population:Income.Persons Below Poverty Level"
            ),
            ("population", "Income.Persons Below Poverty Level")
        )

    def test_invalid_number_raises_error(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation(
                "filter-lt:Education.High School or Higher:not-a-number"
            )


if __name__ == "__main__":
    unittest.main()