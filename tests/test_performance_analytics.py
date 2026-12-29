
import unittest
import polars as pl

from src.processing.performance_analytics import (
    generate_performance_analytics,
)


class TestPerformanceAnalytics(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV002", "DEV002"
            ],
            "activity_type": [
                "coding", "debugging", "coding", "testing"
            ],
            "duration_seconds": [
                10800, 1800, 7200, 3600
            ]
        })

    def test_complete_performance_report(self):
        result = generate_performance_analytics(self.df)

        self.assertEqual(result["total_records"], 4)
        self.assertIn("productivity_insights", result)
        self.assertIn("developer_comparison", result)
        self.assertIn("unusual_activity", result)
        self.assertIn("productivity_summary", result)

    def test_productivity_insights(self):
        result = generate_performance_analytics(self.df)

        self.assertEqual(
            result["productivity_insights"].height, 2
        )

    def test_developer_comparison(self):
        result = generate_performance_analytics(self.df)

        self.assertEqual(
            result["developer_comparison"].height, 2
        )

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "activity_type": [],
            "duration_seconds": [],
        })

        result = generate_performance_analytics(df)

        self.assertEqual(result["total_records"], 0)

    def test_missing_required_columns(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"]
        })

        with self.assertRaises(ValueError):
            generate_performance_analytics(df)

    def test_negative_threshold(self):
        with self.assertRaises(ValueError):
            generate_performance_analytics(
                self.df,
                unusual_activity_threshold=-1
            )

    def test_event_type_input(self):
        df = self.df.rename({
            "activity_type": "event_type"
        })

        result = generate_performance_analytics(df)

        self.assertEqual(result["total_records"], 4)

    def test_duration_input(self):
        df = self.df.rename({
            "duration_seconds": "duration"
        })

        result = generate_performance_analytics(df)

        self.assertEqual(result["total_records"], 4)


if __name__ == "__main__":
    unittest.main()
