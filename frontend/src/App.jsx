
import { useEffect, useState } from "react";

import {
  Card,
  Title,
  Text,
  Metric,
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
  RiSlackLine,
  RiBrainLine,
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

const teamMembers = [
  { id: "01", name: "Lohitha", role: "Team Lead", initial: "L" },
  { id: "02", name: "Harini", role: "Data Collection", initial: "H" },
  { id: "03", name: "Sapana", role: "Analytics", initial: "S" },
];

const navigation = [
  {
    label: "WORKSPACE",
    items: [
      { id: "overview", label: "Overview", icon: RiDashboardLine },
      { id: "focus", label: "Focus Analytics", icon: RiFocus3Line },
      { id: "activity", label: "Activity Timeline", icon: RiTimeLine },
      { id: "interruptions", label: "Interruptions", icon: RiAlertLine },
      {
        id: "switching",
        label: "Context Switching",
        icon: RiArrowLeftRightLine,
      },
      {
        id: "cognitive",
        label: "Cognitive Load",
        icon: RiBrainLine,
      },
    ],
  },
  {
    label: "TOOLS",
    items: [
      { id: "integrations", label: "Integrations", icon: RiGitBranchLine },
      { id: "settings", label: "Settings", icon: RiSettings3Line },
    ],
  },
];

const pageInfo = {
  overview: {
    title: "Developer Overview",
    description: "Monitor focus, productivity and cognitive workload.",
  },
  focus: {
    title: "Focus Analytics",
    description: "Analyze your daily focus time and deep work sessions.",
  },
  activity: {
    title: "Activity Timeline",
    description: "Track your latest developer activities.",
  },
  interruptions: {
    title: "Interruptions",
    description: "Monitor interruptions during your working sessions.",
  },
  switching: {
    title: "Context Switching",
    description: "Understand how frequently you switch between activities.",
  },
  cognitive: {
    title: "Cognitive Load Analytics",
    description: "Review estimated developer workload and activity switching patterns.",
  },
  integrations: {
    title: "Integrations",
    description: "Manage your developer activity data sources.",
  },
  settings: {
    title: "Settings",
    description: "Manage your CogniStream workspace settings.",
  },
};

function RecentActivityList({ activities, loading }) {
  if (loading) {
    return <div className="empty-state">Loading recent activities...</div>;
  }

  if (!activities.length) {
    return <div className="empty-state">No recent activities available.</div>;
  }

  return (
    <div className="recent-activity-list">
      {activities.map((activity, index) => (
        <div
          className="activity-row"
          key={`${activity.title}-${index}`}
        >
          <div
            className={`activity-icon ${
              activity.type === "github"
                ? "github"
                : activity.type === "ide"
                  ? "ide"
                  : activity.type === "slack"
                    ? "slack"
                    : "other"
            }`}
          >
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
  );
}

function App() {
  const [apiStatus, setApiStatus] = useState("Checking...");
  const [summary, setSummary] = useState(null);
  const [recentActivities, setRecentActivities] = useState([]);
  const [activityLoading, setActivityLoading] = useState(true);
  const [summaryLoading, setSummaryLoading] = useState(true);
  const [cognitiveLoad, setCognitiveLoad] = useState(null);
  const [cognitiveLoading, setCognitiveLoading] = useState(true);
  const [cognitiveError, setCognitiveError] = useState("");
  const [activePage, setActivePage] = useState("overview");

  // Header functionality states
  const [searchTerm, setSearchTerm] = useState("");
  const [activePanel, setActivePanel] = useState("");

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

    apiRequest("/dashboard/cognitive-load")
      .then((data) => setCognitiveLoad(data))
      .catch((error) => {
        console.error("Cognitive Load API error:", error);
        setCognitiveError("Unable to load cognitive load analytics.");
      })
      .finally(() => setCognitiveLoading(false));
  }, []);

  // Keyboard shortcut: Ctrl + K
  useEffect(() => {
    const handleShortcut = (event) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setActivePanel("search");
        document.getElementById("analytics-search")?.focus();
      }

      if (event.key === "Escape") {
        setActivePanel("");
        setSearchTerm("");
      }
    };

    window.addEventListener("keydown", handleShortcut);

    return () => window.removeEventListener("keydown", handleShortcut);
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

  const currentPage = pageInfo[activePage];

  const filteredPages = Object.entries(pageInfo).filter(([id, page]) => {
    const query = searchTerm.toLowerCase().trim();

    return (
      page.title.toLowerCase().includes(query) ||
      page.description.toLowerCase().includes(query) ||
      id.toLowerCase().includes(query)
    );
  });

  const openPage = (id) => {
    setActivePage(id);
    setSearchTerm("");
    setActivePanel("");
  };

  const renderMetric = (metric) => {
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
  };

  const renderPage = () => {
    switch (activePage) {
      case "overview":
        return (
          <>
            <section className="welcome-section">
              <div>
                <h2>
                  Welcome back, Lohitha <span>✦</span>
                </h2>
                <p>
                  Here's what's happening with your developer activity today.
                </p>
              </div>

              <div className="date-label">
                <RiTimeLine />
                <span>Weekly Overview</span>
              </div>
            </section>

            <section className="metrics-grid">
              {metrics.map(renderMetric)}
            </section>

            <section className="charts-grid">
              <Card className="dashboard-card focus-card">
                <div className="section-heading">
                  <div>
                    <div className="section-eyebrow">
                      PRODUCTIVITY INSIGHTS
                    </div>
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
                  <span>
                    <RiArrowUpLine /> Consistent performance
                  </span>
                  <Badge color="emerald">Good</Badge>
                </div>
              </Card>

              <Card className="dashboard-card recent-card">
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

                <RecentActivityList
                  activities={recentActivities}
                  loading={activityLoading}
                />
              </Card>
            </section>
          </>
        );

      case "focus":
        return (
          <>
            <section className="metrics-grid">
              {metrics.slice(0, 2).map(renderMetric)}
            </section>

            <Card className="dashboard-card">
              <div className="section-heading">
                <div>
                  <div className="section-eyebrow">
                    PRODUCTIVITY INSIGHTS
                  </div>
                  <Title>Weekly Focus Hours</Title>
                  <Text>Daily focus time across the week</Text>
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

            <Card className="dashboard-card">
              <Title>Activity Distribution</Title>
              <Text>How your working time is distributed</Text>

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
            </Card>
          </>
        );

      case "activity":
        return (
          <Card className="dashboard-card recent-card">
            <div className="section-heading">
              <div>
                <div className="section-eyebrow">DEVELOPER EVENTS</div>
                <Title>Activity Timeline</Title>
                <Text>Latest events received from FastAPI</Text>
              </div>
              <Badge color="blue">Activity Feed</Badge>
            </div>

            <RecentActivityList
              activities={recentActivities}
              loading={activityLoading}
            />
          </Card>
        );

      case "interruptions":
        return (
          <>
            <section className="metrics-grid">
              {renderMetric(metrics[2])}
            </section>

            <Card className="dashboard-card">
              <div className="section-heading">
                <div>
                  <div className="section-eyebrow">WORK DISRUPTIONS</div>
                  <Title>Interruption Activity</Title>
                  <Text>Events that may interrupt developer focus</Text>
                </div>
                <Badge color="orange">Monitoring</Badge>
              </div>

              <RecentActivityList
                activities={recentActivities.filter(
                  (item) => item.type === "slack"
                )}
                loading={activityLoading}
              />
            </Card>

            <Card className="dashboard-card">
              <Title>Interruption Analysis</Title>
              <Text>
                Detailed interruption frequency analytics will be available
                when the analytics module is integrated.
              </Text>
            </Card>
          </>
        );

      case "switching":
        return (
          <>
            <section className="metrics-grid">
              {renderMetric(metrics[3])}
            </section>

            <Card className="dashboard-card">
              <div className="section-eyebrow">WORK PATTERNS</div>
              <Title>Context Switching Analysis</Title>
              <Text>
                Understand how frequently developer activities change.
              </Text>

              <div className="switching-categories">
                <Title>Activity Categories</Title>
                <div className="activity-legend">
                  {activityData.map((item, index) => (
                    <div className="legend-item" key={item.name}>
                      <span className={`legend-dot legend-${index}`}></span>
                      <span>{item.name}</span>
                      <strong>{item.value}h</strong>
                    </div>
                  ))}
                </div>
              </div>
            </Card>

            <Card className="dashboard-card">
              <Title>Context Switching Insights</Title>
              <Text>
                Detailed switching patterns and frequency analysis will be
                available after integration with the analytics module.
              </Text>
            </Card>
          </>
        );

      case "cognitive": {
        const developer =
          cognitiveLoad?.developer_report?.[0] ||
          cognitiveLoad?.high_load_developers?.[0] ||
          null;

        const cognitiveMetrics = [
          {
            title: "Total Records",
            value: cognitiveLoad?.total_records ?? "—",
            description: "Activity records analyzed",
            color: "blue",
          },
          {
            title: "Valid Records",
            value: cognitiveLoad?.valid_records ?? "—",
            description: "Records included in analysis",
            color: "purple",
          },
          {
            title: "Context Switches",
            value: cognitiveLoad?.total_context_switches ?? "—",
            description: "Activity type changes detected",
            color: "pink",
          },
          {
            title: "Estimated Workload Score",
            value:
              developer?.workload_score !== undefined
                ? `${developer.workload_score}%`
                : "—",
            description: "Heuristic workload indicator",
            color: "orange",
          },
        ];

        return (
          <>
            {cognitiveLoading ? (
              <Card className="dashboard-card">
                <Text>Loading cognitive load analytics...</Text>
              </Card>
            ) : cognitiveError ? (
              <Card className="dashboard-card">
                <Badge color="red">API Error</Badge>
                <Text>{cognitiveError}</Text>
              </Card>
            ) : (
              <>
                <section className="metrics-grid">
                  {cognitiveMetrics.map((item) => (
                    <Card className={`metric-card ${item.color}`} key={item.title}>
                      <div className="metric-top">
                        <div className={`metric-icon ${item.color}`}>
                          <RiBrainLine />
                        </div>
                        <span className="metric-period">ANALYTICS</span>
                      </div>
                      <Text>{item.title}</Text>
                      <div className="metric-value">
                        <Metric>{item.value}</Metric>
                      </div>
                      <div className="metric-description">
                        <span>{item.description}</span>
                      </div>
                    </Card>
                  ))}
                </section>

                <section className="charts-grid">
                  <Card className="dashboard-card">
                    <div className="section-heading">
                      <div>
                        <div className="section-eyebrow">DEVELOPER ANALYSIS</div>
                        <Title>Developer Workload</Title>
                        <Text>Estimated workload based on recorded activity patterns</Text>
                      </div>
                      <Badge color={developer?.high_load ? "orange" : "emerald"}>
                        {developer?.high_load ? "High Load" : "Within Threshold"}
                      </Badge>
                    </div>

                    {developer ? (
                      <div className="team-members-list">
                        <div className="team-member-row">
                          <div className="team-member-avatar">
                            {(developer.developer_id || "D").charAt(0).toUpperCase()}
                          </div>
                          <div className="team-member-details">
                            <strong>{developer.developer_id || "Developer"}</strong>
                            <span>{developer.activity_count ?? 0} activity records</span>
                          </div>
                          <Badge color="blue">
                            {developer.workload_score ?? 0}% score
                          </Badge>
                        </div>
                      </div>
                    ) : (
                      <div className="empty-state">No developer workload data available.</div>
                    )}

                    <div className="score-footer">
                      <span>
                        Switching frequency: {developer?.switching_frequency ?? 0}%
                      </span>
                      <span>High-load threshold: {cognitiveLoad?.high_load_threshold ?? 70}%</span>
                    </div>
                  </Card>

                  <Card className="dashboard-card">
                    <div className="section-eyebrow">DATA QUALITY</div>
                    <Title>Analysis Summary</Title>
                    <Text>Records processed by the cognitive load analytics module</Text>
                    <div className="activity-legend">
                      <div className="legend-item">
                        <span>Valid records</span>
                        <strong>{cognitiveLoad?.valid_records ?? 0}</strong>
                      </div>
                      <div className="legend-item">
                        <span>Invalid records</span>
                        <strong>{cognitiveLoad?.invalid_records ?? 0}</strong>
                      </div>
                      <div className="legend-item">
                        <span>Developer context switches</span>
                        <strong>{developer?.context_switches ?? 0}</strong>
                      </div>
                    </div>
                  </Card>
                </section>

                <Card className="dashboard-card">
                  <Title>How to read this score</Title>
                  <Text>
                    Workload Score is an estimated indicator calculated from the available activity data and context-switching frequency. It is not a direct measurement of a developer's mental stress or actual cognitive state. The current result is based on the records supplied to the analytics API.
                  </Text>
                </Card>
              </>
            )}
          </>
        );
      }

      case "integrations":
        return (
          <section className="charts-grid">
            {[
              {
                name: "GitHub",
                description: "Collect repository and code contribution events.",
                icon: RiGitBranchLine,
              },
              {
                name: "Slack",
                description: "Collect communication and interruption events.",
                icon: RiSlackLine,
              },
              {
                name: "VS Code",
                description: "Track IDE activity and developer sessions.",
                icon: RiCodeSSlashLine,
              },
            ].map((item) => {
              const Icon = item.icon;

              return (
                <Card className="dashboard-card" key={item.name}>
                  <div className="metric-icon blue">
                    <Icon />
                  </div>
                  <Title>{item.name}</Title>
                  <Text>{item.description}</Text>

                  <div className="integration-status">
                    <Badge color="orange">Integration status pending</Badge>
                  </div>
                </Card>
              );
            })}
          </section>
        );

      case "settings":
        return (
          <section className="settings-section">
            <Card className="dashboard-card team-card">
              <div className="section-heading">
                <div>
                  <div className="section-eyebrow">
                    WORKSPACE MANAGEMENT
                  </div>
                  <Title>Team Members</Title>
                  <Text>
                    People working on the CogniStream project.
                  </Text>
                </div>

                <Badge color="blue">3 Members</Badge>
              </div>

              <div className="team-members-list">
                {teamMembers.map((member) => (
                  <div className="team-member-row" key={member.id}>
                    <div className="team-member-avatar">
                      {member.initial}
                    </div>

                    <div className="team-member-details">
                      <strong>
                        Member {member.id} — {member.name}
                      </strong>
                      <span>{member.role}</span>
                    </div>

                    {member.id === "01" && (
                      <Badge color="blue">Team Lead</Badge>
                    )}
                  </div>
                ))}
              </div>
            </Card>
          </section>
        );

      default:
        return null;
    }
  };

  return (
    <div className="app-layout">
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

        {navigation.map((group) => (
          <div key={group.label}>
            <div
              className={`menu-label ${
                group.label === "TOOLS" ? "tools-label" : ""
              }`}
            >
              {group.label}
            </div>

            <nav>
              {group.items.map((item) => {
                const Icon = item.icon;

                return (
                  <button
                    type="button"
                    key={item.id}
                    className={`nav-item ${
                      activePage === item.id ? "active" : ""
                    }`}
                    onClick={() => {
                      setActivePage(item.id);
                      setActivePanel("");
                    }}
                    aria-current={
                      activePage === item.id ? "page" : undefined
                    }
                    style={{
                      width: "100%",
                      border: "none",
                      textAlign: "left",
                      cursor: "pointer",
                      font: "inherit",
                    }}
                  >
                    <Icon />
                    <span>{item.label}</span>
                  </button>
                );
              })}
            </nav>
          </div>
        ))}

        <div className="sidebar-bottom">
          <div className="backend-card">
            <div className="backend-heading">
              <span
                className="backend-indicator"
                style={{
                  background:
                    apiStatus === "Connected" ? "#22c55e" : "#f59e0b",
                }}
              ></span>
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
            <RiSettings3Line
              className="profile-settings"
              onClick={() => setActivePage("settings")}
              style={{ cursor: "pointer" }}
            />
          </div>
        </div>
      </aside>

      <main className="main-content" id="overview">
        <header className="topbar">
          <div>
            <div className="breadcrumb">
              WORKSPACE / {currentPage.title.toUpperCase()}
            </div>
            <h1>{currentPage.title}</h1>
            <p>{currentPage.description}</p>
          </div>

          <div className="top-actions">
            {/* Search */}
            <div className="search-container">
              <div className="search-box">
                <RiSearchLine />
                <input
                  id="analytics-search"
                  type="text"
                  placeholder="Search analytics..."
                  value={searchTerm}
                  onChange={(event) => {
                    setSearchTerm(event.target.value);
                    setActivePanel("search");
                  }}
                  onFocus={() => setActivePanel("search")}
                />
                <kbd>Ctrl K</kbd>
              </div>

              {activePanel === "search" && searchTerm.trim() && (
                <div className="header-dropdown">
                  {filteredPages.length > 0 ? (
                    filteredPages.map(([id, page]) => (
                      <button
                        type="button"
                        key={id}
                        onClick={() => openPage(id)}
                      >
                        {page.title}
                      </button>
                    ))
                  ) : (
                    <p>No pages found.</p>
                  )}
                </div>
              )}
            </div>

            {/* Notifications */}
            <div className="header-menu-wrapper">
              <button
                className="notification-button"
                aria-label="Notifications"
                type="button"
                onClick={() =>
                  setActivePanel(
                    activePanel === "notifications"
                      ? ""
                      : "notifications"
                  )
                }
              >
                <RiNotification3Line />
                <span className="notification-dot"></span>
              </button>

              {activePanel === "notifications" && (
                <div className="header-dropdown notification-dropdown">
                  <strong>Notifications</strong>
                  <p>Welcome to CogniStream!</p>
                  <p>Check your latest developer activities.</p>
                  <p>Backend status: {apiStatus}</p>
                </div>
              )}
            </div>

            {/* Profile */}
            <div className="header-menu-wrapper">
              <button
                className="header-avatar"
                type="button"
                aria-label="Open profile menu"
                onClick={() =>
                  setActivePanel(
                    activePanel === "profile" ? "" : "profile"
                  )
                }
              >
                L
              </button>

              {activePanel === "profile" && (
                <div className="header-dropdown profile-dropdown">
                  <strong>Lohitha</strong>
                  <p>Team Lead</p>
                  <button
                    type="button"
                    onClick={() => openPage("settings")}
                  >
                    <RiSettings3Line />
                    Settings
                  </button>
                </div>
              )}
            </div>
          </div>
        </header>

        {renderPage()}

        <footer className="dashboard-footer">
          <span>
            © 2026 CogniStream. Developer Intelligence Platform.
          </span>
          <span>Built for better focus. Powered by data.</span>
        </footer>
      </main>
    </div>
  );
}

export default App;
