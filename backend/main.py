
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.processing.data_loader import load_activity_data
from src.processing.cognitive_load import generate_cognitive_load_report

app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State & Cognitive Load Analytics",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CogniStream API!",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/dashboard/summary")
def dashboard_summary():
    return {
        "total_focus_hours": 32.5,
        "deep_work_hours": 18,
        "interruptions": 16,
        "context_switches": 42
    }


@app.get("/dashboard/recent-activity")
def recent_activity():
    return [
        {
            "title": "GitHub Activity",
            "description": "Code contribution recorded",
            "time": "10:30 AM",
            "type": "github"
        },
        {
            "title": "IDE Session",
            "description": "Deep work session completed",
            "time": "11:45 AM",
            "type": "ide"
        },
        {
            "title": "Slack Notification",
            "description": "New interruption detected",
            "time": "12:15 PM",
            "type": "slack"
        }
    ]


@app.get("/dashboard/cognitive-load")
def cognitive_load():
    df = load_activity_data()

    if df.is_empty():
        return {
            "message": "No activity data available",
            "total_records": 0,
            "developer_report": []
        }

    report = generate_cognitive_load_report(df)

    return report
