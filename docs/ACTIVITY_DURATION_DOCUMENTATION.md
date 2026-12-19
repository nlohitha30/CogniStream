
# Developer Activity Duration Analytics

## 1. Overview

Developer Activity Duration Analytics is a module
in CogniStream that analyzes the time spent by
developers on different activities.

It helps understand developer activity patterns
and identify unusually long activities.

## 2. Features

- Total activity duration calculation.
- Average activity duration calculation.
- Minimum activity duration calculation.
- Maximum activity duration calculation.
- Unusually long activity detection.
- Invalid duration record handling.

## 3. Duration Calculations

The module calculates duration statistics
for each developer.

- Total Duration: Sum of all valid activity durations.
- Average Duration: Average time spent per activity.
- Minimum Duration: Shortest activity duration.
- Maximum Duration: Longest activity duration.

All durations are measured in seconds.

## 4. Long Activity Detection

The module identifies activities exceeding
a configurable duration threshold.

The default threshold is 3600 seconds (1 hour).

Activities exceeding this threshold are
reported as unusually long activities.

## 5. Invalid Record Handling

The module excludes records containing:

- Missing developer IDs.
- Empty developer IDs.
- Missing duration values.
- Non-numeric duration values.
- Negative duration values.
- Infinite duration values.

Invalid records are counted in the report.

## 6. Implementation Files

- src/processing/activity_duration.py
- tests/test_activity_duration.py

## 7. Unit Testing

The module includes tests for:

- Duration calculations.
- Long activity detection.
- Invalid duration records.
- Missing required columns.
- Negative threshold validation.
- Empty datasets.

## 8. Future Enhancements

- Developer productivity trend analysis.
- Activity duration visualization.
- Integration with ClickHouse.
- Real-time duration monitoring.
