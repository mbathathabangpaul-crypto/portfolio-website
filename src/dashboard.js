"use strict";

document.addEventListener("DOMContentLoaded", () => {
  const API_BASE = "http://127.0.0.1:5000";
  const $ = (id) => document.getElementById(id);

  const elements = {
    visitors: $("totalVisitors"),
    projects: $("projectViews"),
    downloads: $("cvDownloads"),
    pages: $("pageViews"),
    apiStatus: $("apiStatus"),
    sidebarStatus: $("sidebarApiStatus"),
    refresh: $("refreshButton"),
    table: $("activityTable"),
    tableRange: $("tableRange"),
    updated: $("lastUpdated"),
    chartNote: $("trafficChartNote"),
    rangeProjects: $("rangeProjectViews"),
    rangeDownloads: $("rangeCvDownloads"),
    rangePages: $("rangePageViews"),
  };

  let selectedDays = 7;
  let trafficChart = null;
  let engagementChart = null;

  const number = (value) => Number(value || 0).toLocaleString("en-ZA");
  const safeCount = (row, key) => Number(row?.[key] ?? 0);

  function setApiStatus(online, message) {
    elements.apiStatus.classList.toggle("offline", !online);
    elements.apiStatus.innerHTML = `<span class="status-dot"></span> ${message}`;
    elements.sidebarStatus.textContent = online ? "Connected" : "Unavailable";
  }

  async function fetchJson(path) {
    const response = await fetch(`${API_BASE}${path}`, {
      method: "GET",
      headers: { Accept: "application/json" },
      cache: "no-store",
    });
    if (!response.ok)
      throw new Error(`API request failed (${response.status})`);
    return response.json();
  }

  function formatDate(dateString) {
    const date = new Date(`${dateString}T00:00:00`);
    if (Number.isNaN(date.getTime())) return dateString || "—";
    return date.toLocaleDateString("en-ZA", { day: "2-digit", month: "short" });
  }

  function renderTable(rows) {
    const ordered = [...rows].sort((a, b) =>
      String(b.date).localeCompare(String(a.date)),
    );
    if (!ordered.length) {
      elements.table.innerHTML =
        '<tr><td colspan="5" class="empty-state">No activity has been recorded for this period.</td></tr>';
      return;
    }
    elements.table.innerHTML = ordered
      .map(
        (row) => `
      <tr>
        <td>${formatDate(row.date)}</td>
        <td>${number(row.unique_visitors)}</td>
        <td>${number(row.page_views)}</td>
        <td>${number(row.project_views)}</td>
        <td>${number(row.cv_downloads)}</td>
      </tr>
    `,
      )
      .join("");
  }

  function renderCharts(rows) {
    const ordered = [...rows].sort((a, b) =>
      String(a.date).localeCompare(String(b.date)),
    );
    const labels = ordered.map((row) => formatDate(row.date));
    const visitors = ordered.map((row) => safeCount(row, "unique_visitors"));
    const pageViews = ordered.map((row) => safeCount(row, "page_views"));
    const projectViews = ordered.reduce(
      (sum, row) => sum + safeCount(row, "project_views"),
      0,
    );
    const downloads = ordered.reduce(
      (sum, row) => sum + safeCount(row, "cv_downloads"),
      0,
    );
    const totalPages = ordered.reduce(
      (sum, row) => sum + safeCount(row, "page_views"),
      0,
    );

    elements.rangeProjects.textContent = number(projectViews);
    elements.rangeDownloads.textContent = number(downloads);
    elements.rangePages.textContent = number(totalPages);
    elements.pages.textContent = number(totalPages);
    elements.chartNote.textContent = `${ordered.length} daily records returned for the last ${selectedDays} days.`;

    if (typeof Chart === "undefined") {
      elements.chartNote.textContent =
        "Chart library did not load. Check your internet connection and refresh.";
      return;
    }

    const axisColor = "#8291a9";
    const gridColor = "rgba(148, 163, 184, .10)";
    if (trafficChart) trafficChart.destroy();
    trafficChart = new Chart($("trafficChart"), {
      type: "line",
      data: {
        labels,
        datasets: [
          {
            label: "Unique visitors",
            data: visitors,
            borderColor: "#55d6e8",
            backgroundColor: "rgba(85,214,232,.12)",
            fill: true,
            tension: 0.38,
            borderWidth: 2,
            pointRadius: 2,
            pointHoverRadius: 5,
          },
          {
            label: "Page views",
            data: pageViews,
            borderColor: "#8d9fff",
            backgroundColor: "rgba(141,159,255,.08)",
            fill: true,
            tension: 0.38,
            borderWidth: 2,
            pointRadius: 2,
            pointHoverRadius: 5,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: "index", intersect: false },
        plugins: {
          legend: {
            labels: {
              color: axisColor,
              usePointStyle: true,
              boxWidth: 7,
              boxHeight: 7,
              padding: 18,
              font: { family: "DM Sans", size: 10 },
            },
          },
          tooltip: {
            backgroundColor: "#101a2d",
            titleColor: "#eef3ff",
            bodyColor: "#b7c5dc",
            borderColor: "rgba(148,163,184,.2)",
            borderWidth: 1,
            padding: 11,
          },
        },
        scales: {
          x: {
            ticks: { color: axisColor, maxTicksLimit: 8, font: { size: 9 } },
            grid: { display: false },
            border: { display: false },
          },
          y: {
            beginAtZero: true,
            ticks: { color: axisColor, precision: 0, font: { size: 9 } },
            grid: { color: gridColor },
            border: { display: false },
          },
        },
      },
    });

    if (engagementChart) engagementChart.destroy();
    engagementChart = new Chart($("engagementChart"), {
      type: "doughnut",
      data: {
        labels: ["Project views", "CV downloads", "Page views"],
        datasets: [
          {
            data: [projectViews, downloads, totalPages],
            backgroundColor: ["#7c9cff", "#ad91ff", "#55d6e8"],
            borderColor: "#151f35",
            borderWidth: 5,
            hoverOffset: 5,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: "73%",
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: "#101a2d",
            titleColor: "#eef3ff",
            bodyColor: "#b7c5dc",
            borderColor: "rgba(148,163,184,.2)",
            borderWidth: 1,
            padding: 10,
          },
        },
      },
    });
  }

  async function loadDashboard() {
    elements.refresh.disabled = true;
    elements.refresh.innerHTML = '<span aria-hidden="true">↻</span> Loading';
    try {
      const [stats, analytics] = await Promise.all([
        fetchJson("/api/stats"),
        fetchJson(`/api/analytics?days=${selectedDays}`),
      ]);

      elements.visitors.textContent = number(stats.total_visitors);
      elements.projects.textContent = number(stats.project_views);
      elements.downloads.textContent = number(stats.cv_downloads);

      const rows = Array.isArray(analytics.daily_activity)
        ? analytics.daily_activity
        : [];
      renderCharts(rows);
      renderTable(rows);
      elements.tableRange.textContent = `Last ${selectedDays} days`;
      elements.updated.textContent = `Updated ${new Date().toLocaleTimeString("en-ZA", { hour: "2-digit", minute: "2-digit" })}`;
      setApiStatus(true, "API connected");
    } catch (error) {
      console.error("Unable to load dashboard analytics:", error);
      setApiStatus(false, "API unavailable");
      elements.chartNote.textContent =
        "Could not load analytics. Make sure the Flask backend is running at 127.0.0.1:5000.";
      elements.table.innerHTML =
        '<tr><td colspan="5" class="empty-state">Analytics unavailable. Start the Flask backend, then refresh this dashboard.</td></tr>';
      elements.updated.textContent = "Update failed";
    } finally {
      elements.refresh.disabled = false;
      elements.refresh.innerHTML = '<span aria-hidden="true">↻</span> Refresh';
    }
  }

  document.querySelectorAll(".range-button").forEach((button) => {
    button.addEventListener("click", () => {
      const days = Number(button.dataset.days);
      if (![7, 30, 90].includes(days) || days === selectedDays) return;
      selectedDays = days;
      document
        .querySelectorAll(".range-button")
        .forEach((item) => item.classList.toggle("active", item === button));
      loadDashboard();
    });
  });

  elements.refresh.addEventListener("click", loadDashboard);
  loadDashboard();
  window.setInterval(loadDashboard, 60000);
});
