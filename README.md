# CogniStream – Developer Flow-State & Cognitive Load Analytics

## Project Overview

CogniStream is a developer productivity analytics platform that helps understand developers' focus time, interruptions, and context switching.

Instead of measuring productivity only through commits and completed tasks, CogniStream analyzes developer activity events to identify focus patterns and productivity challenges.

## Problem Statement

Developers frequently lose focus because of interruptions, notifications, meetings, and switching between different tasks.

CogniStream aims to identify these problems using activity data and meaningful analytics.

## Technology Stack

- **Python:** Data extraction and processing.
- **Apache Airflow:** Scheduling and managing data pipelines.
- **ClickHouse:** Storing and querying activity data.
- **Polars:** Data cleaning and transformation.
- **React:** Building the dashboard interface.
- **Tremor.js:** Displaying analytics charts and metrics.
- **FastAPI:** Providing data through backend APIs.
- **GitHub:** Version control and team collaboration.

## Project Modules

1. Activity Data Collection
2. Data Pipeline Orchestration
3. Data Storage and Processing
4. Focus and Interruption Analytics
5. Developer Analytics Dashboard
6. Backend API Integration

## Backend API Integration

CogniStream uses FastAPI to provide dashboard information to the React frontend.

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns API welcome message |
| GET | `/health` | Checks backend health status |
| GET | `/dashboard/summary` | Returns dashboard KPI summary |

### Dashboard Summary Metrics

The summary API currently returns sample values for:

- Total Focus Time: 32.5 hours
- Deep Work Hours: 18
- Interruptions: 16
- Context Switches: 42

The React