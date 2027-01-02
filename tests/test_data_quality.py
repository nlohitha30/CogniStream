
import unittest
import polars as pl

from src.processing.data_quality import generate_quality_report

class TestDataQuality(unittest.TestCase):

    def test_quality_report(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", "DEV002"],
            "event_type": ["coding", "debugging", "debugging"],
        })

        report = generate_quality_report(df)

        self.assertEqual(report["total_records"], 3)
        self.assertEqual(report["duplicate_records"], 1)
        self.assertEqual(report["missing_values"]["developer_id"], 0)

    def test_valid_and_invalid_records(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", None],
            "event_type": ["coding", "debugging", "testing"],
        })

        report = generate_quality_report(df)

        self.assertEqual(report["total_records"], 3)
        self.assertEqual(report["valid_records"], 2)
        self.assertEqual(report["invalid_records"], 1)

    def test_quality_percentage(self):
        df = pl.DataFrame({
            "developer_id": ["DEV001", "DEV002", None],
            "event_type": ["coding", "debugging", "testing"],
        })

        report = generate_quality_report(df)

        self.assertEqual(report["quality_percentage"], 66.67)

    def test_empty_dataframe(self):
        df = pl.DataFrame({
            "developer_id": [],
            "event_type": [],
        })

        report = generate_quality_report(df)

        self.assertEqual(report["total_records"], 0)
        self.assertEqual(report["quality_percentage"], 0.0)

if __name__ == "__main__":
    unittest.main()