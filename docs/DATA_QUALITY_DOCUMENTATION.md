# CogniStream – Data Quality Module

## 1. Introduction

The Data Quality Module is developed as part of the CogniStream project. Its purpose is to check the quality and reliability of activity data before further processing and analytics.

## 2. Objectives

- Identify missing values in datasets.
- Detect duplicate records.
- Generate data quality reports.
- Improve data reliability.
- Support future analytics integration.

## 3. Project Structure

```text
CogniStream-Git/
│
├── src/
│   └── processing/
│       ├── activity_processor.py
│       └── data_quality.py
│
├── tests/
│   ├── test_activity_processor.py
│   └── test_data_quality.py
│
└── docs/
    └── DATA_QUALITY_DOCUMENTATION.md
```

## 4. Implemented Functionality

### A. Missing Value Detection
Identifies and counts missing values in the dataset.

### B. Duplicate Record Detection
Identifies duplicate records to help maintain data consistency.

### C. Data Quality Report
Generates a report containing data quality information.

## 5. Files Developed

| File | Description |
|---|---|
| data_quality.py | Data quality reporting functionality |
| test_data_quality.py | Unit tests for data quality |

## 6. Testing and Validation

Command used:

```bash
py -m unittest discover -s tests -v
```

### Test Results

| Test Case | Result |
|---|---|
| test_cleaning_invalid_records | PASS |
| test_missing_required_column | PASS |
| test_quality_report | PASS |

**Total Tests:** 3

**Passed:** 3

**Failed:** 0

## 7. GitHub Contribution

- Project: CogniStream
- Branch: feature/sapana-analytics
- Commit: Add data quality report and tests
- Pull Request: #2

## 8. Future Enhancements

- Total records calculation.
- Valid and invalid record counting.
- Data quality percentage calculation.
- ClickHouse integration.
- Dashboard visualization.

## 9. Conclusion

The Data Quality Module improves the reliability of CogniStream activity data by identifying missing values and duplicate records. It provides a foundation for future data processing and analytics improvements.