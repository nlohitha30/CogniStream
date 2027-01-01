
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

        expected_reports = [
            "cleaned_data",
            "quality_report",
            "duration_report",
            "cognitive_load_report",
            "activity_trend_report",
            "productivity_insights",
            "performance_ranking",
            "top_performers",
            "activity_efficiency_report",
            "performance_analytics"
        ]

        for report in expected_reports:
            self.assertIn(report, result)

    def test_cognitive_load_report_contains_developers(self):
        result = generate_analytics_summary(self.df)

        report = result["cognitive_load_report"]

        self.assertEqual(len(report["developer_report"]), 2)

    def test_total_cleaned_records(self):
        result = generate_analytics_summary(self.df)

        self.assertEqual(result["total_cleaned_records"], 4)

    def test_cleaned_data_is_polars_dataframe(self):
        result = generate_analytics_summary(self.df)

        self.assertIsInstance(result["cleaned_data"], pl.DataFrame)

    def test_cleaned_data_record_count(self):
        result = generate_analytics_summary(self.df)

        self.assertEqual(result["cleaned_data"].height, 4)

    def test_custom_top_n_parameter(self):
        result = generate_analytics_summary(self.df, top_n=1)

        self.assertIn("top_performers", result)

    def test_custom_threshold_parameters(self):
        result = generate_analytics_summary(
            self.df,
            long_activity_threshold=1800,
            high_load_threshold=60.0,
            unusual_activity_threshold=7200
        )

        self.assertIn("duration_report", result)
        self.assertIn("cognitive_load_report", result)
        self.assertIn("performance_analytics", result)


    def test_workload_distribution_report(self):
        result = generate_analytics_summary(self.df)

        self.assertIn("workload_distribution_report", result)

        report = result["workload_distribution_report"]

        self.assertIn("total_developers", report)
        self.assertIn("total_activities", report)
        self.assertIn("total_working_duration", report)
        self.assertIn("developer_workloads", report)

    def test_workload_distribution_contains_developers(self):
        result = generate_analytics_summary(self.df)

        report = result["workload_distribution_report"]

        self.assertGreaterEqual(report["total_developers"], 1)
        self.assertEqual(
            report["total_activities"],
            report["valid_records"],
        )


if __name__ == "__main__":
    unittest.main()
