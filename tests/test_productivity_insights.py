
import unittest
import polars as pl

from src.processing.productivity_insights import (
    generate_productivity_insights,
    compare_developer_productivity,
    detect_unusual_activity,
)


class TestProductivityInsights(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV002",
                "DEV002", "DEV003"
            ],
            "activity_type": [
                "coding", "debugging", "coding",
                "testing", "debugging"
            ],
            "duration_seconds": [
                10800, 1800, 7200, 1800, 900
            ]
        })

    def test_productivity_summary(self):
        result = generate_productivity_insights(self.df)

        self.assertEqual(result.height, 3)
        self.assertIn("productivity_level", result.columns)
        self.assertIn("insight", result.columns)
        self.assertIn("recommendation", result.columns)

    def test_total_coding_time(self):
        result = generate_productivity_insights(self.df)

        dev1 = result.filter(
            pl.col("developer_id") == "DEV001"
        )

        self.assertAlmostEqual(
            dev1["total_coding_time"][0], 3.0
        )

    def test_high_productivity(self):
        result = generate_productivity_insights(self.df)

        dev1 = result.filter(
            pl.col("developer_id") == "DEV001"
        )

        self.assertEqual(
            dev1["productivity_level"][0], "Medium"
        )

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "activity_type": [],
            "duration_seconds": []
        })

        result = generate_productivity_insights(df)

        self.assertEqual(result.height, 0)

    def test_missing_required_column(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"],
            "activity_type": ["coding"]
        })

        with self.assertRaises(ValueError):
            generate_productivity_insights(df)

    def test_invalid_duration_records(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002"],
            "activity_type": ["coding", "coding"],
            "duration_seconds": [-100, 3600]
        })

        result = generate_productivity_insights(df)

        self.assertEqual(result.height, 1)


    def test_developer_productivity_comparison(self):
        result = compare_developer_productivity(self.df)

        self.assertEqual(result.height, 3)
        self.assertEqual(
            result["developer_id"][0], "DEV001"
        )
        self.assertAlmostEqual(
            result["coding_time_hours"][0], 3.0
        )

    def test_unusual_activity_detection(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", "DEV003"],
            "duration_seconds": [36000, 18000, 3600]
        })

        result = detect_unusual_activity(df)

        self.assertEqual(result.height, 3)
        self.assertIn("activity_status", result.columns)
        self.assertEqual(
            result.filter(
                pl.col("developer_id") == "DEV001"
            )["activity_status"][0],
            "Unusually High"
        )

    def test_empty_comparison(self):
        df = pl.DataFrame({
            "developer_id": [],
            "activity_type": [],
            "duration_seconds": []
        })

        result = compare_developer_productivity(df)

        self.assertEqual(result.height, 0)

    def test_missing_comparison_columns(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"]
        })

        with self.assertRaises(ValueError):
            compare_developer_productivity(df)


if __name__ == "__main__":
    unittest.main()
