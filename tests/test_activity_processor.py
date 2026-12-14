
import unittest
import polars as pl

from src.processing.activity_processor import clean_activity_data


class TestActivityProcessor(unittest.TestCase):

    def test_cleaning_invalid_records(self):

        data = pl.DataFrame({
            "developer_id": [
                "DEV001",
                "DEV001",
                "",
                "DEV002",
                "DEV003",
                "DEV004"
            ],
            "event_type": [
                "CODING",
                "CODING",
                "debugging",
                "meeting",
                "coding",
                "DEBUGGING"
            ],
            "event_timestamp": [
                "2026-12-14 10:00:00",
                "2026-12-14 10:00:00",
                "2026-12-14 10:15:00",
                "invalid-date",
                "2026-12-14 11:00:00",
                "2026-12-14 11:15:00"
            ],
           
"duration_seconds": pl.Series(
    "duration_seconds",
    ["900", "900", "300", "600", "-100", "invalid"],
    dtype=pl.String

            )
        })

        cleaned = clean_activity_data(data)

        self.assertEqual(cleaned.height, 2)

        self.assertEqual(
            cleaned["event_type"].to_list(),
            ["coding", "debugging"]
        )

        self.assertEqual(
            cleaned["event_timestamp"].dtype,
            pl.Datetime
        )

        self.assertEqual(
            cleaned["duration_seconds"].dtype,
            pl.Float64
        )

        self.assertIsNone(
            cleaned.filter(
                pl.col("developer_id") == "DEV004"
            )["duration_seconds"][0]
        )

    def test_missing_required_column(self):

        data = pl.DataFrame({
            "developer_id": ["DEV001"],
            "event_type": ["coding"]
        })

        with self.assertRaises(ValueError):
            clean_activity_data(data)


if __name__ == "__main__":
    unittest.main()
