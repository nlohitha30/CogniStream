# Productivity Insights Documentation

## 1. Overview

The Productivity Insights module analyzes developer activity data and generates productivity summaries, developer comparisons, and unusual activity detection.

It helps understand coding patterns and provides recommendations to improve developer productivity.

## 2. Module Location

`src/processing/productivity_insights.py`

## 3. Main Features

### A. Productivity Insights

Function: `generate_productivity_insights(df)`

- Calculates total coding time in hours.
- Calculates total activity hours.
- Counts coding activities.
- Assigns productivity levels.
- Generates insights and recommendations.

**Productivity levels:**

| Level | Coding Time |
|---|---|
| High | 6 hours or more |
| Medium | 2 to less than 6 hours |
| Low | Less than 2 hours |

### B. Developer Productivity Comparison

Function: `compare_developer_productivity(df)`

- Compares developers based on coding time.
- Includes developers without coding activity with zero coding hours.
- Sorts developers by coding time in descending order.

### C. Unusual Activity Detection

Function: `detect_unusual_activity(df, threshold_seconds=28800)`

- Detects unusually long activity durations.
- Uses 8 hours as the default threshold.
- Labels activity as `Unusually High` or `Normal`.
- Allows a custom threshold.

## 4. Data Cleaning and Validation

The module includes:

- Required column validation.
- Developer ID cleaning.
- Activity type normalization.
- Duration conversion to numeric values.
- Removal of missing and invalid records.
- Removal of negative durations.

## 5. Required Input Columns

| Column | Description |
|---|---|
| `developer_id` | Unique developer identifier |
| `activity_type` | Type of developer activity |
| `duration_seconds` | Activity duration in seconds |

## 6. Testing

Test file: `tests/test_productivity_insights.py`

The module includes 10 unit tests covering:

1. Productivity summary.
2. Total coding time.
3. High productivity classification.
4. Empty DataFrame.
5. Missing required columns.
6. Invalid duration records.
7. Developer productivity comparison.
8. Unusual activity detection.
9. Empty comparison.
10. Missing comparison columns.

**Test execution command:**

`py -m unittest discover -s tests -p "test_productivity_insights.py" -v`

**Latest documented test result:** 10 tests passed successfully.

## 7. Technologies Used

- Python
- Polars
- Unittest

## 8. Future Enhancements

- ClickHouse integration.
- Advanced developer performance analytics.
- Productivity trend visualization.
- Integration with the CogniStream analytics pipeline.
