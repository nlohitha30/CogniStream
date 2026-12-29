
import json
from datetime import datetime, timezone
from pathlib import Path


def extract_slack_activity():
    """Generate mock Slack developer activity events."""

    activity_events = [
        {
            "event_id": "SL001",
            "platform": "Slack",
            "developer": "Harini",
            "activity_type": "message",
            "channel": "project-cognistream",
            "description": "Shared project development progress"
        },
        {
            "event_id": "SL002",
            "platform": "Slack",
            "developer": "Harini",
            "activity_type": "file_shared",
            "channel": "project-cognistream",
            "description": "Shared activity extraction details"
        },
        {
            "event_id": "SL003",
            "platform": "Slack",
            "developer": "Harini",
            "activity_type": "discussion",
            "channel": "team-discussion",
            "description": "Discussed Week 1 project tasks"
        }
    ]

    timestamp = datetime.now(timezone.utc).isoformat()

    for event in activity_events:
        event["timestamp"] = timestamp

    return activity_events


def save_slack_activity(events):
    """Save Slack activity events as JSON."""

    project_root = Path(__file__).resolve().parents[2]

    output_folder = project_root / "data" / "slack_activity"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "slack_activity.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"Slack activity saved successfully: {output_file}")
    print(f"Total events extracted: {len(events)}")


if __name__ == "__main__":
    events = extract_slack_activity()
    save_slack_activity(events)
