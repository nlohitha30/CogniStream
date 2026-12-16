
import json
from datetime import datetime, timezone
from pathlib import Path


def extract_vscode_activity():
    """Generate mock VS Code IDE activity events."""

    activity_events = [
        {
            "event_id": "IDE001",
            "platform": "VS Code",
            "developer": "Harini",
            "activity_type": "file_created",
            "file_name": "github_extractor.py",
            "description": "Created GitHub activity extraction script"
        },
        {
            "event_id": "IDE002",
            "platform": "VS Code",
            "developer": "Harini",
            "activity_type": "code_edited",
            "file_name": "slack_extractor.py",
            "description": "Edited Slack activity extraction script"
        },
        {
            "event_id": "IDE003",
            "platform": "VS Code",
            "developer": "Harini",
            "activity_type": "code_saved",
            "file_name": "vscode_extractor.py",
            "description": "Saved VS Code activity extraction script"
        }
    ]

    timestamp = datetime.now(timezone.utc).isoformat()

    for event in activity_events:
        event["timestamp"] = timestamp

    return activity_events


def save_vscode_activity(events):
    """Save VS Code activity events as JSON."""

    project_root = Path(__file__).resolve().parents[2]

    output_folder = project_root / "data" / "ide_activity"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "vscode_activity.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"VS Code activity saved successfully: {output_file}")
    print(f"Total events extracted: {len(events)}")


if __name__ == "__main__":
    events = extract_vscode_activity()
    save_vscode_activity(events)
