
import unittest
import polars as pl

from src.processing.performance_ranking import (
    generate_performance_ranking,
    get_top_performers,
)


class TestPerformanceRanking(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001",
                "DEV002", "DEV002",
                "DEV003", "DEV003",
                "DEV004",
            ],
            "activity_type": [
                "coding", "debugging",
                "coding", "testing",
                "coding", "debugging",
                "testing",
            ],
            "duration_seconds": [
                10800, 1800,
                7200, 3600,
                3600, 1200,
                5000,
            ]
        })

    def test_performance_ranking(self):
        result = generate_performance_ranking(self.df)

        self.assertEqual(result.height, 3)
        self.assertEqual(
            result["developer_id"].to_list(),
            ["DEV001", "DEV002", "DEV003"]
        )

    def test_ranking_values(self):
        result = generate_performance_ranking(self.df)

        self.assertEqual(
            result["rank"].to_list(),
            [1, 2, 3]
        )

    def test_top_performers(self):
        result = get_top_performers(self.df, top_n=2)

        self.assertEqual(result.height, 2)
        self.assertEqual(
            result["developer_id"].to_list(),
            ["DEV001", "DEV002"]
        )

    def test_tied_developer_ranking(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", "DEV003"],
            "activity_type": ["coding", "coding", "coding"],
            "duration_seconds": [7200, 7200, 3600],
        })

        result = generate_performance_ranking(df)

        self.assertEqual(
            result["rank"].to_list(),
            [1, 1, 3]
        )

    def test_invalid_durations_are_removed(self):
        df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV001", "DEV001"
            ],
            "activity_type": [
                "coding", "coding", "coding", "coding"
            ],
            "duration_seconds": [
                3600.0, -100.0, float("nan"), float("inf")
            ],
        })

        result = generate_performance_ranking(df)

        self.assertEqual(result.height, 1)
        self.assertEqual(
            result["total_coding_time_seconds"][0],
            3600.0
        )

    def test_developers_without_coding_activity(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002"],
            "activity_type": ["debugging", "testing"],
            "duration_seconds": [1800, 3600],
        })

        result = generate_performance_ranking(df)

        self.assertTrue(result.is_empty())

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "activity_type": [],
            "duration_seconds": [],
        })

        result = generate_performance_ranking(df)

        self.assertTrue(result.is_empty())

    def test_missing_required_columns(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"],
        })

        with self.assertRaises(ValueError):
            generate_performance_ranking(df)

    def test_invalid_top_n(self):
        with self.assertRaises(ValueError):
            get_top_performers(self.df, top_n=0)


if __name__ == "__main__":
    unittest.main()
