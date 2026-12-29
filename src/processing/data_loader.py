import polars as pl
from pathlib import Path


def load_activity_data() -> pl.DataFrame:
    """
    Load GitHub, Slack and VS Code activity JSON files
    and standardize their column names.
    """

    project_root = Path(__file__).resolve().parents[2]

    data_files = [
        project_root / "data/github_activity/github_activity.json",
        project_root / "data/slack_activity/slack_activity.json",
        project_root / "data/ide_activity/vscode_activity.json",
    ]

    frames = []

    for file_path in data_files:
        if not file_path.exists():
            continue

        df = pl.read_json(file_path)

        if df.is_empty():
            continue

        rename_columns = {}

        if "developer" in df.columns:
            rename_columns["developer"] = "developer_id"

        if "activity_type" in df.columns:
            rename_columns["activity_type"] = "event_type"

        if "timestamp" in df.columns:
            rename_columns["timestamp"] = "event_timestamp"

        df = df.rename(rename_columns)

        frames.append(df)

    if not frames:
        return pl.DataFrame()

    combined_df = pl.concat(
        frames,
        how="diagonal_relaxed"
    )

    return combined_df
