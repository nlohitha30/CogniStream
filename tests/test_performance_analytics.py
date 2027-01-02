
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



    def test_nan_and_infinite_durations_are_removed(self):
        df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV001",
                "DEV001", "DEV001"
            ],
            "activity_type": [
                "coding", "coding", "coding",
                "coding", "coding"
            ],
            "duration_seconds": [
                100.0, float("nan"), float("inf"),
                float("-inf"), -10.0
            ]
        })

        result = generate_performance_analytics(df)

        self.assertEqual(result["total_records"], 1)

    def test_duration_outputs_use_seconds(self):
        result = generate_performance_analytics(self.df)

        insights = result["productivity_insights"]
        comparison = result["developer_comparison"]
        summary = result["productivity_summary"]

        dev001 = insights.filter(
            pl.col("developer_id") == "DEV001"
        ).row(0, named=True)

        self.assertEqual(dev001["total_coding_time"], 10800.0)
        self.assertEqual(dev001["total_activity_seconds"], 12600.0)

        comparison_dev001 = comparison.filter(
            pl.col("developer_id") == "DEV001"
        ).row(0, named=True)

        self.assertEqual(
            comparison_dev001["coding_time_seconds"], 10800.0
        )

        summary_dev001 = summary.filter(
            pl.col("developer_id") == "DEV001"
        ).row(0, named=True)

        self.assertEqual(
            summary_dev001["total_coding_time"], 10800.0
        )

    def test_developer_without_coding_activity(self):
        df = pl.DataFrame({
            "developer_id": ["DEV003", "DEV003"],
            "activity_type": ["debugging", "testing"],
            "duration_seconds": [1800.0, 3600.0]
        })

        result = generate_performance_analytics(df)

        insights = result["productivity_insights"]
        comparison = result["developer_comparison"]

        self.assertEqual(insights.height, 1)
        self.assertEqual(comparison.height, 1)

        self.assertEqual(
            insights["total_coding_time"][0], 0.0
        )

        self.assertEqual(
            comparison["coding_time_seconds"][0], 0.0
        )

    def test_empty_data_all_reports(self):
        df = pl.DataFrame({
            "developer_id": [],
            "activity_type": [],
            "duration_seconds": []
        })

        result = generate_performance_analytics(df)

        self.assertEqual(result["total_records"], 0)

        self.assertTrue(
            result["productivity_insights"].is_empty()
        )
        self.assertTrue(
            result["developer_comparison"].is_empty()
        )
        self.assertTrue(
            result["unusual_activity"].is_empty()
        )
        self.assertTrue(
            result["productivity_summary"].is_empty()
        )

    def test_nan_and_infinite_thresholds(self):
        for threshold in [
            float("nan"),
            float("inf"),
            float("-inf")
        ]:
            with self.subTest(threshold=threshold):
                with self.assertRaises(ValueError):
                    generate_performance_analytics(
                        self.df,
                        unusual_activity_threshold=threshold
                    )



if __name__ == "__main__":
    unittest.main()
