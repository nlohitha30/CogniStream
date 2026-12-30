
import unittest
import polars as pl

from src.processing.activity_efficiency import (
    generate_activity_efficiency_report,
)


class TestActivityEfficiency(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV001",
                "DEV002", "DEV002", "DEV002",
            ],
            "activity_type": [
                "coding", "debugging", "testing",
                "coding", "debugging", "testing",
            ],
            "duration_seconds": [
                7200, 1800, 3600,
                3600, 7200, 1800,
            ],
        })

    def test_activity_efficiency_report(self):
        result = generate_activity_efficiency_report(self.df)
        self.assertEqual(result.height, 2)

    def test_coding_time_calculation(self):
        result = generate_activity_efficiency_report(self.df)
        self.assertEqual(
            result["coding_time_seconds"].to_list(),
            [7200.0, 3600.0],
        )

    def test_debugging_time_calculation(self):
        result = generate_activity_efficiency_report(self.df)
        self.assertEqual(
            result["debugging_time_seconds"].to_list(),
            [1800.0, 7200.0],
        )

    def test_testing_time_calculation(self):
        result = generate_activity_efficiency_report(self.df)
        self.assertEqual(
            result["testing_time_seconds"].to_list(),
            [3600.0, 1800.0],
        )

    def test_coding_percentage(self):
        result = generate_activity_efficiency_report(self.df)
        self.assertAlmostEqual(
            result["coding_percentage"][0],
            57.142857,
            places=5,
        )

    def test_most_time_consuming_activity(self):
        result = generate_activity_efficiency_report(self.df)
        self.assertEqual(
            result["most_time_consuming_activity"].to_list(),
            ["coding", "debugging"],
        )

    def test_invalid_durations_removed(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"] * 4,
            "activity_type": ["coding"] * 4,
            "duration_seconds": [
                3600.0, -100.0, float("nan"), float("inf")
            ],
        })

        result = generate_activity_efficiency_report(df)

        self.assertEqual(result.height, 1)
        self.assertEqual(result["coding_time_seconds"][0], 3600.0)

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "activity_type": [],
            "duration_seconds": [],
        })

        result = generate_activity_efficiency_report(df)
        self.assertTrue(result.is_empty())

    def test_missing_required_columns(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"],
        })

        with self.assertRaises(ValueError):
            generate_activity_efficiency_report(df)

    def test_zero_duration(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"],
            "activity_type": ["coding"],
            "duration_seconds": [0],
        })

        result = generate_activity_efficiency_report(df)

        self.assertEqual(result["coding_percentage"][0], 0.0)
        self.assertEqual(
            result["most_time_consuming_activity"][0],
            "coding",
        )


if __name__ == "__main__":
    unittest.main()
