
# Developer Activity Analytics Integration

## 1. Overview

The Analytics Integration module combines multiple CogniStream data processing modules into one workflow. It generates a consolidated developer activity analytics summary.

## 2. Modules Integrated

- Activity Processor: Cleans and validates developer activity data.
- Data Quality: Reports valid records, invalid records, missing values, duplicates, and quality percentage.
- Activity Duration: Calculates activity duration statistics and detects long activities.
- Cognitive Load: Estimates developer workload using activity switching frequency.

## 3. Main Function

`generate_analytics_summary(df, long_activity_threshold=3600, high_load_threshold=70.0)`

This function accepts a Polars DataFrame and configurable thresholds.

## 4. Workflow

1. Accept developer activity data.
2. Clean activity records.
3. Generate the data quality report.
4. Generate the activity duration report.
5. Generate the cognitive-load report.
6. Return a combined analytics summary.

## 5. Output

The integration returns:

- Cleaned activity data.
- Data quality report.
- Activity duration report.
- Cognitive-load report.
- Total cleaned records.

## 6. Cognitive Load Analytics

The cognitive-load report includes:

- Developer activity count.
- Context switches.
- Switching frequency.
- Workload score.
- High-load developer identification.

The workload score is a rule-based estimate based on activity switching frequency. It is not a direct measurement of mental workload.

## 7. Testing

Integration tests cover:

- Combined analytics report generation.
- Cognitive-load developer reporting.
- Total cleaned record calculation.

Integration tests: 3 passed.

Complete project test suite: 26 passed.

## 8. Technologies Used

- Python
- Polars
- Unit Testing
- Git and GitHub

## 9. Future Enhancements

- ClickHouse integration.
- Dashboard visualization.
- Advanced developer activity analytics.
- Improved cognitive-load estimation.

## 10. Conclusion

CogniStream integrates data cleaning, data quality, activity duration, and cognitive-load analytics into a single analytics workflow.
