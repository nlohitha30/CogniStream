
import unittest
import polars as pl

from src.processing.cognitive_load import (
    generate_cognitive_load_report
)


class TestCognitiveLoad(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV001",
                "DEV002", "DEV002"
            ],
            "event_type": [
                "coding", "debugging", "coding",
                "coding", "coding"
            ],
            "event_timestamp": [
                "2026-12-21 10:00:00",
                "2026-12-21 10:10:00",
                "2026-12-21 10:20:00",
                "2026-12-21 10:00:00",
                "2026-12-21 10:20:00"
            ]
        })

    def test_context_switch_calculation(self):
        report = generate_cognitive_load_report(self.df)

        dev = report["developer_report"][0]

        self.assertEqual(dev["context_switches"], 2)

    def test_workload_score(self):
        report = generate_cognitive_load_report(self.df)

        dev = report["developer_report"][0]

        self.assertEqual(dev["workload_score"], 100.0)

    def test_high_load_detection(self):
        report = generate_cognitive_load_report(
            self.df,
            high_load_threshold=70
        )

        self.assertEqual(
            len(report["high_load_developers"]), 1
        )

        self.assertEqual(
            report["high_load_developers"][0]["developer_id"],
            "DEV001"
        )

    def test_empty_dataframe(self):
        empty_df = pl.DataFrame(schema={
            "developer_id": pl.String,
            "event_type": pl.String,
            "event_timestamp": pl.String
        })

        report = generate_cognitive_load_report(empty_df)

        self.assertEqual(report["valid_records"], 0)
        self.assertEqual(report["total_context_switches"], 0)
        self.assertEqual(report["developer_report"], [])

    def test_missing_required_column(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"],
            "event_type": ["coding"]
        })

        with self.assertRaises(ValueError):
            generate_cognitive_load_report(df)

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            generate_cognitive_load_report(
                self.df,
                high_load_threshold=120
            )


if __name__ == "__main__":
    unittest.main()
