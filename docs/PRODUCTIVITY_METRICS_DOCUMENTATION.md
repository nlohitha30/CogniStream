\# Developer Productivity Metrics



\## 1. Project Overview

The Developer Productivity Metrics module analyzes developer activities to measure coding performance and activity patterns.



\## 2. Objectives

\- Calculate total coding time per developer.

\- Calculate average activity duration.

\- Count coding activities.

\- Count debugging activities.

\- Generate developer productivity summaries.



\## 3. Technologies Used

\- Python

\- Polars

\- Unittest



\## 4. Implemented Functions



| Function | Description |

|---|---|

| calculate\_total\_coding\_time() | Calculates total coding time for each developer. |

| calculate\_average\_activity\_duration() | Calculates average duration of all activities. |

| count\_coding\_activities() | Counts coding activities. |

| count\_debugging\_activities() | Counts debugging activities. |

| generate\_productivity\_summary() | Generates a productivity summary for each developer. |



\## 5. Input Data

The module uses a Polars DataFrame containing:

\- developer\_id

\- activity\_type

\- duration



\## 6. Output

The module generates productivity information, including:

\- Total coding time

\- Average activity duration

\- Number of coding activities

\- Number of debugging activities



\## 7. Testing

Unit tests are implemented using Python Unittest.



All 5 productivity metrics tests passed successfully.



\## 8. Future Enhancements

\- Developer productivity visualization.

\- ClickHouse integration.

\- Real-time productivity monitoring.

\- Developer performance trend analysis.



\## 9. Conclusion

The Developer Productivity Metrics module provides useful insights into developer activities and supports the CogniStream analytics system.

