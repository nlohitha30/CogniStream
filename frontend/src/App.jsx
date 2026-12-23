
import { useEffect, useState } from "react";
import {
  Card,
  Title,
  Text,
  Metric,
  Flex,
  Badge,
  BarChart,
  DonutChart,
} from "@tremor/react";

import {
  RiDashboardLine,
  RiFocus3Line,
  RiTimeLine,
  RiAlertLine,
  RiArrowLeftRightLine,
  RiSearchLine,
  RiNotification3Line,
  RiCodeSSlashLine,
  RiGitBranchLine,
  RiSettings3Line,
  RiArrowUpLine,
  RiPulseLine,
} from "@remixicon/react";

import { apiRequest } from "./services/api";
import "./App.css";

const focusData = [
  { day: "Mon", "Focus Hours": 5 },
  { day: "Tue", "Focus Hours": 6 },
  { day: "Wed", "Focus Hours": 4 },
  { day: "Thu", "Focus Hours": 7 },
  { day: "Fri", "Focus Hours": 5 },
  { day: "Sat", "Focus Hours": 3 },
  { day: "Sun", "Focus Hours": 2 },
];

const activityData = [
  { name: "Coding", value: 18 },
  { name: "Meetings", value: 6 },
  { name: "Reviews", value: 8 },
  { name: "Debugging", value: 5 },
];

function App() {
  const [apiStatus, setApiStatus] = useState("Checking...");
  const [summary, setSummary] = useState(null);
  const [recentActivities, setRecentActivities] = useState([]);
  const [activityLoading, setActivityLoading] = useState(true);
  const [summaryLoading, setSummaryLoading] = useState(true);

  useEffect(() => {
    apiRequest("/health")
      .then(() => setApiStatus("Connected"))
      .catch((error) => {
        console.error("Backend connection error:", error);
        setApiStatus("Disconnected");
      });

    apiRequest("/dashboard/summary")
      .then((data) => setSummary(data))
      .catch((error) => console.error("Summary API error:", error))
      .finally(() => setSummaryLoading(false));

    apiRequest("/dashboard/recent-activity")
      .then((data) => setRecentActivities(data))
      .catch((error) => console.error("Recent activity API error:", error))
      .finally(() => setActivityLoading(false));
  }, []);

  const metrics = [
    {
      title: "Total Focus Hours",
      value: summary?.total_focus_hours,
      suffix: "hrs",
      description: "Overall focused working time",
      icon: RiFocus3Line,
      color: "blue",
    },
    {
      title: "Deep Work Sessions",
      value: summary?.deep_work_hours,
      suffix: "hrs",
      description: "Recorded deep work hours",
      icon: RiTimeLine,
      color: "purple",
    },
    {
      title: "Interruptions",
      value: summary?.interruptions,
      suffix: "",
      description: "Detected interruptions",
      icon: RiAlertLine,
      color: "orange",
    },
    {
      title: "Context Switches",
      value: summary?.context_switches,
      suffix: "",
      description: "Switches between activities",
      icon: RiArrowLeftRightLine,
      color: "pink",
    },
  ];

  return (
    <div className="app-layout">
      {/* Sidebar */}
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <RiPulseLine />
          </div>
          <div>
            <h2>CogniStream</h2>
            <span>Developer Intelligence</span>
          </div>
        </div>

        <div className="menu-label">WORKSPACE</div>

        <nav>
          <a href="#overview" className="nav-item active">
            <RiDashboardLine />
            <span>Overview</span>
          </a>

          <a href="#focus" className="nav-item">
            <RiFocus3Line />
            <span>Focus Analytics</span>
          </a>

          <a href="#activity" className="nav-item">
            <RiTimeLine />
            <span>Activity Timeline</span>
          </a>

          <a href="#interruptions" className="nav-item">
            <RiAlertLine />
            <span>Interruptions</span>
          </a>

          <a href="#switching" className="nav-item">
            <RiArrowLeftRightLine />
            <span>Context Switching</span>
          </a>
        </nav>

        <div className="menu-label tools-label">TOOLS</div>

        <nav>
          <a href="#github" className="nav-item">
            <RiGitBranchLine />
            <span>Integrations</span>
          </a>

          <a href="#settings" className="nav-item">
            <RiSettings3Line />
            <span>Settings</span>
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className="backend-card">
            <div className="backend-heading">
              <span className="backend-indicator"></span>
              System Status
            </div>
            <strong>{apiStatus}</strong>
            <small>FastAPI connection</small>
          </div>

          <div className="profile">
            <div className="avatar">L</div>
            <div className="profile-info">
              <strong>Lohitha</strong>
              <span>Team Lead</span>
            </div>
            <RiSettings3Line className="profile-settings" />
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content" id="overview">
        {/* Header */}
        <header className="topbar">
          <div>
            <div className="breadcrumb">WORKSPACE / OVERVIEW</div>
            <h1>Developer Overview</h1>
            <p>Monitor focus, productivity and cognitive workload.</p>
          </div>

          <div className="top-actions">
            <div className="search-box">
              <RiSearchLine />
              <span>Search analytics...</span>
              <kbd>⌘ K</kbd>
            </div>

            <button className="notification-button" aria-label="Notifications">
              <RiNotification3Line />
              <span className="notification-dot"></span>
            </button>

            <div className="header-avatar">L</div>
          </div>
        </header>

        {/* Welcome */}
        <section className="welcome-section">
          <div>
            <h2>Welcome back, Lohitha <span>✦</span></h2>
            <p>Here's what's happening with your developer activity today.</p>
          </div>

          <div className="date-label">
            <RiTimeLine />
            <span>Weekly Overview</span>
          </div>
        </section>

        {/* KPI Cards */}
        <section className="metrics-grid">
          {metrics.map((metric) => {
            const Icon = metric.icon;

            return (
              <Card className={`metric-card ${metric.color}`} key={metric.title}>
                <div className="metric-top">
                  <div className={`metric-icon ${metric.color}`}>
                    <Icon />
                  </div>
                  <span className="metric-period">THIS WEEK</span>
                </div>

                <Text>{metric.title}</Text>

                <div className="metric-value">
                  <Metric>
                    {summaryLoading
                      ? "..."
                      : metric.value !== undefined
                        ? metric.value
                        : "—"}
                  </Metric>
                  {metric.suffix && <span>{metric.suffix}</span>}
                </div>

                <div className="metric-description">
                  <span>{metric.description}</span>
                </div>
              </Card>
            );
          })}
        </section>

        {/* Analytics Charts */}
        <section className="charts-grid">
          <Card className="dashboard-card focus-card" id="focus">
            <div className="section-heading">
              <div>
                <div className="section-eyebrow">PRODUCTIVITY INSIGHTS</div>
                <Title>Focus Time Analytics</Title>
                <Text>Your daily focus hours throughout the week</Text>
              </div>
              <Badge color="blue">Weekly</Badge>
            </div>

            <div className="chart">
              <BarChart
                data={focusData}
                index="day"
                categories={["Focus Hours"]}
                colors={["indigo"]}
                yAxisWidth={40}
                showLegend={false}
                showAnimation
              />
            </div>
          </Card>

          <Card className="dashboard-card distribution-card">
            <div className="section-heading">
              <div>
                <div className="section-eyebrow">WORK PATTERNS</div>
                <Title>Activity Distribution</Title>
                <Text>Time spent across activities</Text>
              </div>
            </div>

            <div className="donut-area">
              <DonutChart
                data={activityData}
                category="value"
                index="name"
                colors={["indigo", "violet", "cyan", "fuchsia"]}
                showAnimation
                showLabel
              />
            </div>

            <div className="activity-legend">
              {activityData.map((item, index) => (
                <div className="legend-item" key={item.name}>
                  <span className={`legend-dot legend-${index}`}></span>
                  <span>{item.name}</span>
                  <strong>{item.value}h</strong>
                </div>
              ))}
            </div>
          </Card>
        </section>

        {/* Bottom Sections */}
        <section className="bottom-grid">
          <Card className="dashboard-card productivity-card">
            <div className="section-eyebrow">TEAM PERFORMANCE</div>
            <Title>Productivity Score</Title>
            <Text>Your overall weekly productivity indicator</Text>

            <div className="productivity-score">
              <div className="score-ring">
                <div className="score-inner">
                  <strong>78%</strong>
                  <span>On Track</span>
                </div>
              </div>
            </div>

            <div className="score-footer">
              <span><RiArrowUpLine /> Consistent performance</span>
              <Badge color="emerald">Good</Badge>
            </div>
          </Card>

          <Card className="dashboard-card recent-card" id="activity">
            <div className="section-heading">
              <div>
                <div className="section-eyebrow">LIVE WORKSPACE</div>
                <Title>Recent Activity</Title>
                <Text>Latest developer events from your backend</Text>
              </div>
              <span className="live-label">
                <span></span> LIVE
              </span>
            </div>

            {activityLoading ? (
              <div className="empty-state">Loading recent activities...</div>
            ) : recentActivities.length > 0 ? (
              <div className="recent-activity-list">
                {recentActivities.map((activity, index) => (
                  <div className="activity-row" key={`${activity.title}-${index}`}>
                    <div className={`activity-icon ${
                      activity.type === "github"
                        ? "github"
                        : activity.type === "ide"
                          ? "ide"
                          : activity.type === "slack"
                            ? "slack"
                            : "other"
                    }`}>
                      {activity.type === "github" ? (
                        <RiGitBranchLine />
                      ) : activity.type === "ide" ? (
                        <RiCodeSSlashLine />
                      ) : (
                        <RiNotification3Line />
                      )}
                    </div>

                    <div className="activity-details">
                      <strong>{activity.title}</strong>
                      <span>{activity.description}</span>
                    </div>

                    <time>{activity.time}</time>
                  </div>
                ))}
              </div>
            ) : (
              <div className="empty-state">
                No recent activities available.
              </div>
            )}
          </Card>
        </section>

        <footer className="dashboard-footer">
          <span>© 2026 CogniStream. Developer Intelligence Platform.</span>
          <span>Built for better focus. Powered by data.</span>
        </footer>
      </main>
    </div>
  );
}

export default App;
