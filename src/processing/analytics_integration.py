
import polars as pl

from src.processing.activity_processor import clean_activity_data
from src.processing.data_quality import generate_quality_report
from src.processing.activity_duration import generate_duration_report
from src.processing.cognitive_load import generate_cognitive_load_report
from src.processing.activity_trends import generate_activity_trend_report
from src.processing.productivity_insights import generate_productivity_insights
from src.processing.performance_ranking import (
    generate_performance_ranking,
    get_top_performers,
)
from src.processing.activity_efficiency import (
    generate_activity_efficiency_report,
)
from src.processing.performance_analytics import (
    generate_performance_analytics,
)


def generate_analytics_summary(
    df: pl.DataFrame,
    long_activity_threshold: float = 3600,
    high_load_threshold: float = 70.0,
    unusual_activity_threshold: float = 28800,
    top_n: int = 3,
) -> dict:
    """
    Generate a complete combined developer activity analytics summary.
    """

    # Step 1: Clean activity data
    cleaned_df = clean_activity_data(df)

    # Step 2: Generate reports using cleaned event data
    quality_report = generate_quality_report(cleaned_df)

    duration_report = generate_duration_report(
        cleaned_df,
        long_activity_threshold,
    )

    cognitive_load_report = generate_cognitive_load_report(
        cleaned_df,
        high_load_threshold,
    )

    activity_trend_report = generate_activity_trend_report(
        cleaned_df,
    )

    # Step 3: Normalize columns for productivity analytics
    performance_df = cleaned_df.rename({
        "event_type": "activity_type",
    })

    # Step 4: Generate productivity insights
    productivity_insights = generate_productivity_insights(
        performance_df,
    )

    # Step 5: Generate performance ranking
    performance_ranking = generate_performance_ranking(
        performance_df,
    )

    top_performers = get_top_performers(
        performance_df,
        top_n=top_n,
    )

    # Step 6: Generate activity efficiency report
    activity_efficiency_report = generate_activity_efficiency_report(
        performance_df,
    )

    # Step 7: Generate combined performance analytics
    performance_analytics = generate_performance_analytics(
        performance_df,
        unusual_activity_threshold=unusual_activity_threshold,
    )

    # Step 8: Return all analytics reports
    return {
        "cleaned_data": cleaned_df,
        "quality_report": quality_report,
        "duration_report": duration_report,
        "cognitive_load_report": cognitive_load_report,
        "activity_trend_report": activity_trend_report,
        "productivity_insights": productivity_insights,
        "performance_ranking": performance_ranking,
        "top_performers": top_performers,
        "activity_efficiency_report": activity_efficiency_report,
        "performance_analytics": performance_analytics,
        "total_cleaned_records": cleaned_df.height,
    }
