\# Developer Performance Ranking \& Leaderboard Analytics



\## Overview

The Performance Ranking module ranks developers based on their total coding time. It provides a leaderboard to compare developer coding activity.



\## Features

\- Calculates total coding time for each developer.

\- Ranks developers from highest to lowest coding time.

\- Assigns equal ranks when developers have the same coding time.

\- Supports retrieving top-ranked performers.

\- Excludes invalid, negative, NaN, and infinite duration values.

\- Excludes developers without coding activity.



\## Module Functions



\### generate\_performance\_ranking(df)

Generates a ranking report containing:

\- developer\_id

\- total\_coding\_time\_seconds

\- rank



\### get\_top\_performers(df, top\_n=3)

Returns developers whose rank is within the requested top N positions. Tied developers may cause the result to contain more than N developers.



\## Validation

The module validates required columns and rejects invalid `top\_n` values.



\## Testing

Nine unit tests cover:

\- Performance ranking

\- Ranking positions

\- Top performers

\- Tied developer rankings

\- Invalid duration values

\- Developers without coding activity

\- Empty DataFrames

\- Missing required columns

\- Invalid top N values



The complete project test suite passed successfully with \*\*64 tests\*\*.



