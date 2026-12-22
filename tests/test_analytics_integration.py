
import unittest
import polars as pl

from src.processing.analytics_integration import generate_analytics_summary


class TestAnalyticsIntegration(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": ["dev1", "dev1", "dev1", "dev2"],
            "event_type": ["coding", "debugging", "coding", "coding"],
            "event_timestamp": [
                "2026-12-20 10:00:00",
                "2026-12-20 10:30:00",
                "2026-12-20 11:00:00",
                "2026-12-20 10:00:00"
            ],
            "duration_seconds": [1800, 1200, 1800, 2400]
        })

    def test_all_reports_are_generated(self):
        result = generate_analytics_summary(self.df)

        self.assertIn("quality_report", result)
        self.assertIn("duration_report", result)
        self.assertIn("cognitive_load_report", result)

    def test_cognitive_load_report_contains_developers(self):
        result = generate_analytics_summary(self.df)

        report = result["cognitive_load_report"]

        self.assertEqual(len(report["developer_report"]), 2)

    def test_total_cleaned_records(self):
        result = generate_analytics_summary(self.df)

        self.assertEqual(result["total_cleaned_records"], 4)


if __name__ == "__main__":
    unittest.main()
