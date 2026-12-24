import unittest
from datetime import date

import polars as pl

from src.processing.activity_trends import (
    generate_daily_activity_trends,
    identify_most_active_day,
    generate_activity_type_trends,
    generate_activity_trend_report
)


class TestActivityTrends(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV001",
                "DEV002", "DEV002"
            ],
            "event_type": [
                "coding", "debugging", "coding",
                "coding", "meeting"
            ],
            "event_timestamp": [
                "2026-12-21 10:00:00",
                "2026-12-21 11:00:00",
                "2026-12-22 10:00:00",
                "2026-12-22 12:00:00",
                "2026-12-22 13:00:00"
            ]
        })

    def test_daily_activity_trends(self):
        result = generate_daily_activity_trends(self.df)

        self.assertEqual(result.height, 3)
        self.assertIn("activity_count", result.columns)

    def test_most_active_day(self):
        result = identify_most_active_day(self.df)

        self.assertEqual(result.height, 1)
        self.assertEqual(
            result["activity_date"][0],
            date(2026, 12, 22)
        )
        self.assertEqual(result["total_activities"][0], 3)

    def test_activity_type_trends(self):
        result = generate_activity_type_trends(self.df)

        self.assertEqual(result.height, 4)
        self.assertIn("event_type", result.columns)

    def test_empty_dataframe(self):
        empty_df = pl.DataFrame(schema={
            "developer_id": pl.String,
            "event_type": pl.String,
            "event_timestamp": pl.String
        })

        result = generate_daily_activity_trends(empty_df)

        self.assertEqual(result.height, 0)

    def test_missing_required_column(self):
        invalid_df = pl.DataFrame({
            "developer_id": ["DEV001"],
            "event_type": ["coding"]
        })

        with self.assertRaises(ValueError):
            generate_daily_activity_trends(invalid_df)

    def test_complete_trend_report(self):
        result = generate_activity_trend_report(self.df)

        self.assertIn("daily_trends", result)
        self.assertIn("most_active_day", result)
        self.assertIn("activity_type_trends", result)
        self.assertEqual(result["total_records"], 5)


if __name__ == "__main__":
    unittest.main()