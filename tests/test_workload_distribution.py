
import unittest
import polars as pl

from src.processing.workload_distribution import (
    generate_workload_distribution_report,
)


class TestWorkloadDistribution(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": ["D1", "D1", "D2", "D2", "D3"],
            "duration_seconds": [3600, 1800, 7200, 3600, 900],
        })

    def test_workload_distribution_report(self):
        report = generate_workload_distribution_report(self.df)

        self.assertEqual(report["total_developers"], 3)
        self.assertEqual(report["total_activities"], 5)
        self.assertEqual(report["total_working_duration"], 17100)

    def test_highest_workload_developer(self):
        report = generate_workload_distribution_report(self.df)

        self.assertEqual(
            report["highest_workload_developer"]["developer_id"],
            "D2",
        )

    def test_lowest_workload_developer(self):
        report = generate_workload_distribution_report(self.df)

        self.assertEqual(
            report["lowest_workload_developer"]["developer_id"],
            "D3",
        )

    def test_average_workload(self):
        report = generate_workload_distribution_report(self.df)

        self.assertEqual(report["average_workload"], 5700)

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "duration_seconds": [],
        })

        report = generate_workload_distribution_report(df)

        self.assertEqual(report["total_developers"], 0)
        self.assertEqual(report["total_activities"], 0)
        self.assertEqual(report["developer_workloads"], [])

    def test_invalid_durations_removed(self):
        df = pl.DataFrame({
            "developer_id": ["D1", "D2", "D3"],
            "duration_seconds": [3600, -100, None],
        })

        report = generate_workload_distribution_report(df)

        self.assertEqual(report["valid_records"], 1)
        self.assertEqual(report["invalid_records"], 2)

    def test_missing_required_column(self):
        df = pl.DataFrame({
            "developer_id": ["D1", "D2"],
        })

        with self.assertRaises(ValueError):
            generate_workload_distribution_report(df)

    def test_invalid_input_type(self):
        with self.assertRaises(TypeError):
            generate_workload_distribution_report([])


if __name__ == "__main__":
    unittest.main()
