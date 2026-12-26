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

## 6. Duration Units

All duration values returned in the combined performance analytics report use seconds.

This includes:

- Total coding time.
- Average activity duration.
- Total activity duration.
- Developer comparison coding time.
- Unusual activity duration.

The unusual activity threshold is also specified in seconds. Productivity classification uses hour-based thresholds internally.

## 7. Data Validation

The module:
- Checks required columns.
- Removes missing developer IDs and activity types.
- Removes invalid, negative, NaN, and infinite durations.
- Converts duration values into numeric format.
- Rejects negative, NaN, and infinite unusual-activity thresholds.

## 8. Testing

Dedicated tests are available in:

`tests/test_performance_analytics.py`

All 13 dedicated performance analytics tests passed successfully.

The complete project test suite will be run after the review updates.

## 9. Future Enhancements

- Integration with ClickHouse.
- Developer performance dashboard visualization.
- Historical performance comparisons.
- Advanced productivity trend analysis.
