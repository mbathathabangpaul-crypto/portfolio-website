document.addEventListener("DOMContentLoaded", () => {
  const API_URL = "http://127.0.0.1:5000";

  const totalVisitors = document.getElementById("totalVisitors");
  const projectViews = document.getElementById("projectViews");
  const cvDownloads = document.getElementById("cvDownloads");

  const apiStatus = document.getElementById("apiStatus");
  const apiMessage = document.getElementById("apiMessage");
  const connectionIndicator = document.getElementById("connectionIndicator");

  const lastUpdated = document.getElementById("lastUpdated");
  const refreshButton = document.getElementById("refreshButton");
  const currentYear = document.getElementById("currentYear");

  currentYear.textContent = new Date().getFullYear();

  function formatNumber(value) {
    const number = Number(value);

    if (!Number.isFinite(number) || number < 0) {
      return "--";
    }

    return number.toLocaleString("en-ZA");
  }

  async function loadDashboard() {
    refreshButton.disabled = true;
    refreshButton.textContent = "Refreshing...";

    apiStatus.textContent = "Connecting...";
    apiMessage.textContent = "Retrieving analytics data.";

    try {
      const response = await fetch(`${API_URL}/api/stats`, {
        method: "GET",
        headers: {
          Accept: "application/json",
        },
        cache: "no-store",
      });

      if (!response.ok) {
        throw new Error(`Server returned ${response.status}`);
      }

      const data = await response.json();

      const requiredFields = [
        "total_visitors",
        "project_views",
        "cv_downloads",
      ];

      for (const field of requiredFields) {
        if (
          data[field] === null ||
          data[field] === undefined ||
          !Number.isFinite(Number(data[field])) ||
          Number(data[field]) < 0
        ) {
          throw new Error(`Invalid analytics field: ${field}`);
        }
      }

      totalVisitors.textContent = formatNumber(data.total_visitors);

      projectViews.textContent = formatNumber(data.project_views);

      cvDownloads.textContent = formatNumber(data.cv_downloads);

      apiStatus.textContent = "Connected";
      apiMessage.textContent =
        "Your portfolio analytics data was retrieved successfully.";

      connectionIndicator.textContent = "Online";
      connectionIndicator.classList.add("connected");

      lastUpdated.textContent = `Last updated: ${new Date().toLocaleTimeString("en-ZA")}`;
    } catch (error) {
      console.error("Dashboard analytics error:", error);

      apiStatus.textContent = "Connection failed";

      apiMessage.textContent =
        "Unable to retrieve analytics. Check that your Flask backend is running.";

      connectionIndicator.textContent = "Offline";
      connectionIndicator.classList.remove("connected");

      totalVisitors.textContent = "--";
      projectViews.textContent = "--";
      cvDownloads.textContent = "--";

      lastUpdated.textContent = "Data unavailable";
    } finally {
      refreshButton.disabled = false;
      refreshButton.textContent = "Refresh data";
    }
  }

  refreshButton.addEventListener("click", loadDashboard);

  loadDashboard();
});
