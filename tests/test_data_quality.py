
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
        self.assertEqual(
            report["missing_values"]["developer_id"], 0
        )


if __name__ == "__main__":
    unittest.main()
