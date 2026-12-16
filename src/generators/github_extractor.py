
import json
from datetime import datetime, timezone
from pathlib import Path


def extract_github_activity():
    """Generate mock GitHub developer activity events."""

    activity_events = [
        {
            "event_id": "GH001",
            "platform": "GitHub",
            "developer": "Harini",
            "activity_type": "commit",
            "repository": "CogniStream",
            "description": "Committed developer activity extraction code"
        },
        {
            "event_id": "GH002",
            "platform": "GitHub",
            "developer": "Harini",
            "activity_type": "pull_request",
            "repository": "CogniStream",
            "description": "Created a pull request"
        },
        {
            "event_id": "GH003",
            "platform": "GitHub",
            "developer": "Harini",
            "activity_type": "issue",
            "repository": "CogniStream",
            "description": "Created a project issue"
        }
    ]

    timestamp = datetime.now(timezone.utc).isoformat()

    for event in activity_events:
        event["timestamp"] = timestamp

    return activity_events


def save_github_activity(events):
    """Save GitHub activity events as JSON."""

    project_root = Path(__file__).resolve().parents[2]

    output_folder = project_root / "data" / "github_activity"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "github_activity.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"GitHub activity saved successfully: {output_file}")
    print(f"Total events extracted: {len(events)}")


if __name__ == "__main__":
    events = extract_github_activity()
    save_github_activity(events)
