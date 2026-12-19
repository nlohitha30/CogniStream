
import unittest
import polars as pl

from src.processing.activity_duration import (
    generate_duration_report
)

class TestActivityDuration(unittest.TestCase):

    def test_duration_calculations(self):
        df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV002"
            ],
            "duration_seconds": [
                100.0, 200.0, 300.0
            ]
        })

        report = generate_duration_report(df)

        dev1 = next(
            item for item in report["developer_report"]
            if item["developer_id"] == "DEV001"
        )

        self.assertEqual(dev1["total_duration"], 300.0)
        self.assertEqual(dev1["average_duration"], 150.0)
        self.assertEqual(dev1["minimum_duration"], 100.0)
        self.assertEqual(dev1["maximum_duration"], 200.0)

    def test_long_activity_detection(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", "DEV003"],
            "duration_seconds": [1800.0, 4000.0, 5000.0]
        })

        report = generate_duration_report(df)

        self.assertEqual(report["long_activity_count"], 2)

    def test_invalid_duration_records(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", "DEV003"],
            "duration_seconds": [100.0, -50.0, None]
        })

        report = generate_duration_report(df)

        self.assertEqual(report["valid_records"], 1)
        self.assertEqual(report["invalid_records"], 2)

    def test_missing_required_column(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"]
        })

        with self.assertRaises(ValueError):
            generate_duration_report(df)

    def test_negative_threshold(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001"],
            "duration_seconds": [100.0]
        })

        with self.assertRaises(ValueError):
            generate_duration_report(df, -100)

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "duration_seconds": []
        })

        report = generate_duration_report(df)

        self.assertEqual(report["total_records"], 0)
        self.assertEqual(report["valid_records"], 0)
        self.assertEqual(report["long_activity_count"], 0)

if __name__ == "__main__":
    unittest.main()