
# Cognitive Load Analytics

## 1. Overview

The Cognitive Load Analytics module is a component of the CogniStream project. It analyzes developer activity patterns to estimate workload using activity switching frequency.

The module provides rule-based workload indicators to help identify developers experiencing frequent activity changes.

Note: This workload score is an estimate based on activity switching. It does not directly measure a developer's actual mental or cognitive state.

## 2. Objectives

- Analyze developer activity switching frequency.
- Identify context switches between different activities.
- Calculate a rule-based workload score.
- Detect potentially high workload patterns.
- Generate developer-wise cognitive load reports.

## 3. Input Data

The module uses the following columns:

| Column | Description |
|---|---|
| developer_id | Unique developer identifier |
| event_type | Type of developer activity |
| event_timestamp | Timestamp of the activity |

## 4. Key Features

### Activity Switching

Identifies changes between consecutive developer activities.

### Context Switching

Counts how frequently a developer changes from one activity type to another.

### Switching Frequency

Calculated using:

Switching Frequency = (Context Switches / Possible Switches) × 100

### Workload Score

The workload score is calculated from switching frequency and ranges from 0 to 100.

### High Load Detection

Developers whose workload score meets or exceeds the configured threshold are flagged as high-load developers.

Default threshold: 70.

## 5. Main Function

Function:

`generate_cognitive_load_report(df, high_load_threshold=70.0)`

The function returns:

- Total records
- Valid records
- Invalid records
- Total context switches
- High-load threshold
- High-load developers
- Developer-wise workload report

## 6. Output Fields

| Field | Description |
|---|---|
| developer_id | Developer identifier |
| activity_count | Total activities |
| context_switches | Number of activity changes |
| switching_frequency | Switching percentage |
| workload_score | Estimated workload score |
| high_load | High-load detection result |

## 7. Validation

The module validates required columns and the workload threshold.

Invalid or incomplete activity records are excluded from the analysis.

## 8. Testing

Unit tests cover:

- Context switching calculation
- Workload score calculation
- High-load detection
- Empty DataFrame
- Missing required columns
- Invalid threshold

## 9. Future Enhancements

- Time-based cognitive load analysis.
- Integration with ClickHouse.
- Developer workload visualization.
- Advanced workload prediction models.

## 10. Conclusion

The Cognitive Load Analytics module provides rule-based insights into developer activity switching and estimated workload patterns.

It supports the CogniStream objective of understanding developer workflows and identifying potentially demanding activity patterns.
