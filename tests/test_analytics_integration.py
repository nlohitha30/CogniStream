
import unittest
import polars as pl

from src.processing.analytics_integration import (
    generate_analytics_summary
)


class TestAnalyticsIntegration(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV001", "DEV002"],
            "event_type": ["coding", "debugging", "meeting"],
            "event_timestamp": [
                "2026-12-19 10:00:00",
                "2026-12-19 10:15:00",
                "2026-12-19 11:00:00"
            ],
            "duration_seconds": [900, 1200, 4500]
        })

    def test_analytics_summary(self):
        result = generate_analytics_summary(self.df)

        self.assertIn("cleaned_data", result)
        self.assertIn("quality_report", result)
        self.assertIn("duration_report", result)
        self.assertEqual(result["total_cleaned_records"], 3)

    def test_quality_report(self):
        result = generate_analytics_summary(self.df)

        self.assertEqual(
            result["quality_report"]["total_records"], 3
        )

    def test_duration_report(self):
        result = generate_analytics_summary(self.df)

        self.assertEqual(
            result["duration_report"]["long_activity_count"], 1
        )

    def test_empty_dataframe(self):
        empty_df = self.df.head(0)

        result = generate_analytics_summary(empty_df)

        self.assertEqual(result["total_cleaned_records"], 0)


if __name__ == "__main__":
    unittest.main()
