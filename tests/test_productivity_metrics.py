
import unittest
import polars as pl

from src.processing.productivity_metrics import (
    calculate_total_coding_time,
    calculate_average_activity_duration,
    count_coding_activities,
    count_debugging_activities,
    generate_productivity_summary
)


class TestProductivityMetrics(unittest.TestCase):

    def setUp(self):
        self.df = pl.DataFrame({
            "developer_id": ["D1", "D1", "D2", "D2"],
            "activity_type": [
                "coding", "debugging", "coding", "debugging"
            ],
            "duration": [60, 30, 90, 40]
        })

    def test_total_coding_time(self):
        result = calculate_total_coding_time(self.df)
        self.assertEqual(result["total_coding_time"].sum(), 150)

    def test_average_activity_duration(self):
        result = calculate_average_activity_duration(self.df)
        self.assertEqual(result, 55.0)

    def test_count_coding_activities(self):
        self.assertEqual(count_coding_activities(self.df), 2)

    def test_count_debugging_activities(self):
        self.assertEqual(count_debugging_activities(self.df), 2)

    def test_productivity_summary(self):
        result = generate_productivity_summary(self.df)
        self.assertEqual(result.height, 2)


if __name__ == "__main__":
    unittest.main()
