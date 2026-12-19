
import { useEffect, useState } from "react";

import {
  Card,
  Metric,
  Text,
  Title,
  Badge,
  ProgressBar,
  AreaChart,
  BarChart,
} from "@tremor/react";

import {
  RiDashboardLine,
  RiFocus3Line,
  RiTimeLine,
  RiGitBranchLine,
  RiNotification3Line,
  RiSettings3Line,
  RiSearchLine,
} from "@remixicon/react";

import { apiRequest } from "./services/api";
import "./App.css";

const focusData = [
  { day: "Mon", Focus: 4.5, Interruptions: 2 },
  { day: "Tue", Focus: 5.2, Interruptions: 3 },
  { day: "Wed", Focus: 3.8, Interruptions: 4 },
  { day: "Thu", Focus: 6.1, Interruptions: 2 },
  { day: "Fri", Focus: 5.5, Interruptions: 3 },
  { day: "Sat", Focus: 4.2, Interruptions: 1 },
  { day: "Sun", Focus: 6.4, Interruptions: 1 },
];

const activityData = [
  { category: "Coding", Hours: 18 },
  { category: "Meetings", Hours: 6 },
  { category: "Reviews", Hours: 8 },
  { category: "Debugging", Hours: 5 },
];

function App() {
  const [backendStatus, setBackendStatus] = useState("Checking...");
  const [dashboardSummary, setDashboardSummary] = useState(null);
  const [apiError, setApiError] = useState("");

  useEffect(() => {
    apiRequest("/health")
      .then(() => setBackendStatus("Connected"))
      .catch(() => setBackendStatus("Disconnected"));

    apiRequest("/dashboard/summary")
      .then((data) => {
        setDashboardSummary(data);
        setApiError("");
      })
      .catch((error) => {
        console.error("Dashboard API Error:", error);
        setApiError("Unable to load dashboard data.");
      });
  }, []);

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">C</div>
          <div>
            <h2>CogniStream</h2>
            <span>Developer Analytics</span>
          </div>
        </div>

        <p className="menu-label">WORKSPACE</p>

        <nav>
          <a className="nav-item active" href="#">
            <RiDashboardLine /> Overview
          </a>
          <a className="nav-item" href="#">
            <RiFocus3Line /> Focus Analytics
          </a>
          <a className="nav-item" href="#">
            <RiTimeLine /> Activity Timeline
          </a>
          <a className="nav-item" href="#">
            <RiGitBranchLine /> Context Switching
          </a>
          <a className="nav-item" href="#">
            <RiNotification3Line /> Interruptions
          </a>
        </nav>

        <div className="sidebar-bottom">
          <a className="nav-item" href="#">
            <RiSettings3Line /> Settings
          </a>

          <div className="profile">
            <div className="avatar">LN</div>
            <div>
              <strong>Lohitha</strong>
              <span>Team Lead</span>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <Text>Workspace / Overview</Text>
            <Title>Developer Overview</Title>
          </div>

          <div className="top-actions">
            <div className="search-box">
              <RiSearchLine />
              <span>Search analytics...</span>
            </div>

            <button className="notification">
              <RiNotification3Line />
            </button>

            <div className="avatar">LN</div>
          </div>
        </header>

        <section className="welcome">
          <div>
            <h2>Welcome back, Lohitha!</h2>
            <p>Here is your developer productivity overview.</p>
          </div>

          <Badge
            color={backendStatus === "Connected" ? "green" : "red"}
          >
            Backend: {backendStatus}
          </Badge>
        </section>

        {apiError && (
          <p role="alert" style={{ color: "red" }}>
            {apiError}
          </p>
        )}

        <section className="metrics-grid">
          <Card className="metric-card">
            <Text>Total Focus Time</Text>
            <Metric>
              {dashboardSummary
                ? `${dashboardSummary.total_focus_hours} hrs`
                : "Loading..."}
            </Metric>
          </Card>

          <Card className="metric-card">
            <Text>Deep Work Hours</Text>
            <Metric>
              {dashboardSummary
                ? dashboardSummary.deep_work_hours
                : "Loading..."}
            </Metric>
          </Card>

          <Card className="metric-card">
            <Text>Interruptions</Text>
            <Metric>
              {dashboardSummary
                ? dashboardSummary.interruptions
                : "Loading..."}
            </Metric>
          </Card>

          <Card className="metric-card">
            <Text>Context Switches</Text>
            <Metric>
              {dashboardSummary
                ? dashboardSummary.context_switches
                : "Loading..."}
            </Metric>
          </Card>
        </section>

        <section className="charts-grid">
          <Card>
            <div className="card-heading">
              <div>
                <Title>Focus Time Trends</Title>
                <Text>Daily focus hours vs interruptions</Text>
              </div>

              <Badge color="blue">This Week</Badge>
            </div>

            <AreaChart
              className="chart"
              data={focusData}
              index="day"
              categories={["Focus", "Interruptions"]}
              colors={["blue", "violet"]}
              showLegend
              showGridLines
              showYAxis
              curveType="monotone"
            />
          </Card>

          <Card>
            <Title>Activity Breakdown</Title>
            <Text>Hours spent by activity</Text>

            <BarChart
              className="chart"
              data={activityData}
              index="category"
              categories={["Hours"]}
              colors={["violet"]}
              showLegend={false}
              showGridLines
            />
          </Card>
        </section>

        <section className="bottom-grid">
          <Card>
            <Title>Weekly Productivity</Title>
            <Text>Overall focus goal completion</Text>

            <div className="productivity-value">
              <strong>78%</strong>
              <Badge color="green">On Track</Badge>
            </div>

            <ProgressBar
              value={78}
              color="blue"
              className="progress"
            />

            <Text>78% of your weekly focus goal achieved.</Text>
          </Card>

          <Card>
            <Title>Recent Activity</Title>

            <div className="activity-row">
              <span className="activity-dot blue-dot"></span>
              <div>
                <strong>GitHub Activity</strong>
                <Text>Code contribution recorded</Text>
              </div>
              <small>10:30 AM</small>
            </div>

            <div className="activity-row">
              <span className="activity-dot purple-dot"></span>
              <div>
                <strong>IDE Session</strong>
                <Text>Deep work session completed</Text>
              </div>
              <small>11:45 AM</small>
            </div>

            <div className="activity-row">
              <span className="activity-dot orange-dot"></span>
              <div>
                <strong>Slack Notification</strong>
                <Text>New interruption detected</Text>
              </div>
              <small>12:15 PM</small>
            </div>
          </Card>
        </section>

        <footer>
          CogniStream © 2026 · Developer Flow-State Analytics
        </footer>
      </main>
    </div>
  );
}

export default App;