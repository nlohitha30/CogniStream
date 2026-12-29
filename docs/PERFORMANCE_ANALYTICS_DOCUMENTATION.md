# Combined Developer Performance Analytics

## 1. Overview

The Performance Analytics module combines existing CogniStream productivity metrics and developer insights into one unified analytics report.

It provides an overall view of developer activity, coding performance, productivity levels, and unusual activity durations.

## 2. Module Location

`src/processing/performance_analytics.py`

## 3. Main Function

`generate_performance_analytics(df, unusual_activity_threshold=28800)`

This function generates a combined performance analytics report.

## 4. Features

- Total coding time per developer.
- Average activity duration.
- Coding activity count.
- Debugging activity count.
- Developer productivity summary.
- Productivity levels and recommendations.
- Developer productivity comparison.
- Unusual activity detection.

## 5. Data Compatibility

The module supports both input formats:

- `activity_type` or `event_type`
- `duration` or `duration_seconds`

The data is standardized internally before analytics are generated.

## 6. Data Validation

The module:
- Checks required columns.
- Removes missing developer IDs and activity types.
- Removes invalid and negative durations.
- Converts duration values into numeric format.
- Rejects negative unusual-activity thresholds.

## 7. Testing

Dedicated tests are available in:

`tests/test_performance_analytics.py`

All 8 dedicated tests passed, and the complete project test suite passed with 50 tests.

## 8. Future Enhancements

- Integration with ClickHouse.
- Developer performance dashboard visualization.
- Historical performance comparisons.
- Advanced productivity trend analysis.