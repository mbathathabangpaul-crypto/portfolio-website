document.addEventListener("DOMContentLoaded", () => {
  const API_URL = "http://127.0.0.1:5000";

  // =====================================
  // DOM ELEMENTS
  // =====================================

  const totalVisitors = document.getElementById("totalVisitors");
  const projectViews = document.getElementById("projectViews");
  const cvDownloads = document.getElementById("cvDownloads");

  const weeklyPageViews = document.getElementById("weeklyPageViews");
  const weeklyVisitors = document.getElementById("weeklyVisitors");
  const weeklyProjects = document.getElementById("weeklyProjects");
  const weeklyDownloads = document.getElementById("weeklyDownloads");

  const trendChart = document.getElementById("trendChart");
  const dailyActivity = document.getElementById("dailyActivity");

  const apiStatus = document.getElementById("apiStatus");
  const apiMessage = document.getElementById("apiMessage");
  const connectionIndicator = document.getElementById("connectionIndicator");

  const lastUpdated = document.getElementById("lastUpdated");
  const refreshButton = document.getElementById("refreshButton");
  const currentYear = document.getElementById("currentYear");

  currentYear.textContent = new Date().getFullYear();

  // =====================================
  // HELPERS
  // =====================================

  function formatNumber(value) {
    const number = Number(value);

    if (!Number.isFinite(number) || number < 0) {
      return "--";
    }

    return number.toLocaleString("en-ZA");
  }

  function validateNumber(value, field) {
    const number = Number(value);

    if (
      value === null ||
      value === undefined ||
      !Number.isFinite(number) ||
      number < 0
    ) {
      throw new Error(`Invalid analytics field: ${field}`);
    }

    return number;
  }

  async function fetchJSON(url) {
    const response = await fetch(url, {
      method: "GET",
      headers: {
        Accept: "application/json",
      },
      cache: "no-store",
    });

    if (!response.ok) {
      throw new Error(`Server returned ${response.status}`);
    }

    return response.json();
  }

  // =====================================
  // LIFETIME STATISTICS
  // =====================================

  function updateOverview(data) {
    const visitors = validateNumber(data.total_visitors, "total_visitors");

    const projects = validateNumber(data.project_views, "project_views");

    const downloads = validateNumber(data.cv_downloads, "cv_downloads");

    totalVisitors.textContent = formatNumber(visitors);
    projectViews.textContent = formatNumber(projects);
    cvDownloads.textContent = formatNumber(downloads);
  }

  // =====================================
  // DAILY ANALYTICS VALIDATION
  // =====================================

  function validateDailyActivity(data) {
    if (
      !data ||
      !Array.isArray(data.daily_activity) ||
      data.period_days !== 7
    ) {
      throw new Error("Invalid seven-day analytics response.");
    }

    return data.daily_activity.map((day) => ({
      date: day.date,
      page_views: validateNumber(day.page_views, "page_views"),
      unique_visitors: validateNumber(day.unique_visitors, "unique_visitors"),
      project_views: validateNumber(day.project_views, "project_views"),
      cv_downloads: validateNumber(day.cv_downloads, "cv_downloads"),
    }));
  }

  // =====================================
  // WEEKLY SUMMARY
  // =====================================

  function updateWeeklySummary(days) {
    const totals = days.reduce(
      (summary, day) => {
        summary.page_views += day.page_views;
        summary.project_views += day.project_views;
        summary.cv_downloads += day.cv_downloads;

        return summary;
      },
      {
        page_views: 0,
        project_views: 0,
        cv_downloads: 0,
      },
    );

    // Daily unique visitors are not necessarily
    // unique across the entire seven-day period.
    // Display the sum of daily unique counts as
    // daily visitor occurrences, not lifetime visitors.

    const visitorOccurrences = days.reduce(
      (total, day) => total + day.unique_visitors,
      0,
    );

    weeklyPageViews.textContent = formatNumber(totals.page_views);
    weeklyVisitors.textContent = formatNumber(visitorOccurrences);
    weeklyProjects.textContent = formatNumber(totals.project_views);
    weeklyDownloads.textContent = formatNumber(totals.cv_downloads);
  }

  // =====================================
  // CHART
  // =====================================

  function renderChart(days) {
    trendChart.replaceChildren();

    const maxViews = Math.max(1, ...days.map((day) => day.page_views));

    days.forEach((day) => {
      const wrapper = document.createElement("div");
      wrapper.className = "chart-day";

      const value = document.createElement("span");
      value.className = "chart-day-value";
      value.textContent = formatNumber(day.page_views);

      const track = document.createElement("div");
      track.className = "chart-bar-track";

      const bar = document.createElement("div");
      bar.className = "chart-bar";

      const percentage = (day.page_views / maxViews) * 100;
      bar.style.height = `${Math.max(4, percentage)}%`;

      bar.setAttribute("role", "img");
      bar.setAttribute(
        "aria-label",
        `${day.date}: ${day.page_views} page views`,
      );

      const date = document.createElement("span");
      date.className = "chart-day-label";

      const parsedDate = new Date(`${day.date}T00:00:00`);

      date.textContent = parsedDate.toLocaleDateString("en-ZA", {
        weekday: "short",
      });

      track.appendChild(bar);
      wrapper.append(value, track, date);
      trendChart.appendChild(wrapper);
    });
  }

  // =====================================
  // DAILY ACTIVITY TABLE
  // =====================================

  function renderDailyActivity(days) {
    dailyActivity.replaceChildren();

    days.forEach((day) => {
      const row = document.createElement("tr");

      const parsedDate = new Date(`${day.date}T00:00:00`);

      const dateLabel = parsedDate.toLocaleDateString("en-ZA", {
        day: "2-digit",
        month: "short",
        year: "numeric",
      });

      const values = [
        dateLabel,
        formatNumber(day.page_views),
        formatNumber(day.unique_visitors),
        formatNumber(day.project_views),
        formatNumber(day.cv_downloads),
      ];

      values.forEach((value, index) => {
        const cell = document.createElement("td");

        cell.textContent = value;

        if (index > 0) {
          cell.classList.add("daily-value");
        }

        row.appendChild(cell);
      });

      dailyActivity.appendChild(row);
    });

    if (days.length === 0) {
      const row = document.createElement("tr");
      const cell = document.createElement("td");

      cell.colSpan = 5;
      cell.className = "table-message";
      cell.textContent = "No activity recorded yet.";

      row.appendChild(cell);
      dailyActivity.appendChild(row);
    }
  }

  // =====================================
  // CONNECTION STATUS
  // =====================================

  function updateConnectionStatus(success, message) {
    if (success) {
      apiStatus.textContent = "Connected";
      apiMessage.textContent = message;

      connectionIndicator.textContent = "Online";
      connectionIndicator.classList.add("connected");
    } else {
      apiStatus.textContent = "Connection failed";
      apiMessage.textContent = message;

      connectionIndicator.textContent = "Offline";
      connectionIndicator.classList.remove("connected");
    }
  }

  // =====================================
  // MAIN DASHBOARD REFRESH
  // =====================================

  async function loadDashboard() {
    refreshButton.disabled = true;
    refreshButton.textContent = "Refreshing...";

    apiStatus.textContent = "Connecting...";
    apiMessage.textContent = "Retrieving analytics data.";

    try {
      const [stats, analytics] = await Promise.all([
        fetchJSON(`${API_URL}/api/stats`),
        fetchJSON(`${API_URL}/api/analytics?days=7`),
      ]);

      // Validate everything before updating the UI.
      const days = validateDailyActivity(analytics);

      // Update dashboard sections.
      updateOverview(stats);
      updateWeeklySummary(days);
      renderChart(days);
      renderDailyActivity(days);

      updateConnectionStatus(
        true,
        "Your portfolio analytics data was retrieved successfully.",
      );

      lastUpdated.textContent = `Last updated: ${new Date().toLocaleTimeString("en-ZA")}`;
    } catch (error) {
      console.error("Dashboard analytics error:", error);

      updateConnectionStatus(
        false,
        "Unable to retrieve analytics. Check that your Flask backend is running.",
      );

      // Preserve previously displayed data rather than
      // replacing valid figures with misleading zeroes.
    } finally {
      refreshButton.disabled = false;
      refreshButton.textContent = "↻ Refresh data";
    }
  }

  // =====================================
  // EVENT LISTENERS
  // =====================================

  refreshButton.addEventListener("click", loadDashboard);

  // Initial dashboard load.
  loadDashboard();
});
