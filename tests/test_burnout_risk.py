
import unittest
import polars as pl

from src.processing.burnout_risk import (
    generate_burnout_risk_report
)


class TestBurnoutRisk(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": [
                "DEV001", "DEV001", "DEV001",
                "DEV002", "DEV002"
            ],
            "duration_seconds": [
                5000, 600, 7000, 300, 400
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

    def test_burnout_risk_report(self):
        report = generate_burnout_risk_report(self.df)
        self.assertEqual(report["valid_records"], 5)
        self.assertEqual(len(report["developer_report"]), 2)

    def test_high_risk_detection(self):
        report = generate_burnout_risk_report(
            self.df, high_activity_threshold=3
        )
        dev = report["developer_report"][0]
        self.assertEqual(dev["risk_level"], "High")

    def test_long_session_detection(self):
        report = generate_burnout_risk_report(self.df)
        dev = report["developer_report"][0]
        self.assertEqual(dev["long_sessions"], 2)

    def test_empty_dataframe(self):
        empty_df = pl.DataFrame(schema={
            "developer_id": pl.String,
            "duration_seconds": pl.Float64,
            "event_type": pl.String,
            "event_timestamp": pl.String
        })
        report = generate_burnout_risk_report(empty_df)
        self.assertEqual(report["valid_records"], 0)
        self.assertEqual(report["developer_report"], [])

    def test_missing_required_column(self):
        df = pl.DataFrame({"developer_id": ["DEV001"]})
        with self.assertRaises(ValueError):
            generate_burnout_risk_report(df)

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            generate_burnout_risk_report(
                self.df,
                high_switching_threshold=120
            )


if __name__ == "__main__":
    unittest.main()
