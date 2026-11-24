# API Documentation

## 1. Overview

The Portfolio Analytics Platform provides a REST API developed using Python and Flask.

The API allows the frontend dashboard to communicate with the backend, record visitor activity, retrieve portfolio statistics, and generate analytics reports.

**Base URL:**

```text
http://127.0.0.1:5000
```

**Backend:** Python and Flask  
**Database:** SQLite  
**Response format:** JSON  
**Communication:** HTTP

## 2. Available API Endpoints

| Endpoint             | Method  | Description                     |
| -------------------- | ------- | ------------------------------- |
| `/api/stats`         | GET     | Retrieves portfolio statistics  |
| `/api/events`        | POST    | Records analytics events        |
| `/api/events`        | OPTIONS | Handles CORS preflight requests |
| `/api/recent-events` | GET     | Retrieves recent activity       |
| `/api/analytics`     | GET     | Retrieves daily analytics       |

## 3. Portfolio Statistics

### Endpoint

```http
GET /api/stats
```

### Description

Retrieves the overall portfolio statistics stored in the SQLite database.

### Example Request

```text
http://127.0.0.1:5000/api/stats
```

### Successful Response (200)

```json
{
  "total_visitors": 150,
  "cv_downloads": 25,
  "project_views": 80
}
```

### Possible Error Response (404)

```json
{
  "error": "Statistics record not found"
}
```

## 4. Record Analytics Events

### Endpoint

```http
POST /api/events
```

### Description

Records visitor interactions and stores them in the analytics database.

The API supports three event types:

- `page_view`
- `cv_download`
- `project_view`

### Request Headers

```http
Content-Type: application/json
```

### Example Request: Page View

```json
{
  "event_type": "page_view",
  "visitor_id": "visitor_001",
  "page_path": "/index.html"
}
```

### Example Request: CV Download

```json
{
  "event_type": "cv_download",
  "visitor_id": "visitor_001",
  "page_path": "/index.html"
}
```

### Example Request: Project View

```json
{
  "event_type": "project_view",
  "visitor_id": "visitor_001",
  "page_path": "/projects.html",
  "project_name": "Portfolio Analytics Platform"
}
```

### Successful Response (201)

```json
{
  "message": "Analytics event recorded successfully",
  "event_type": "page_view"
}
```

### Possible Error Responses

**400 - Invalid JSON**

```json
{
  "error": "Invalid JSON data"
}
```

**400 - Invalid event type**

```json
{
  "error": "Invalid event type"
}
```

**400 - Missing visitor ID**

```json
{
  "error": "A visitor ID is required"
}
```

**400 - Missing project name**

```json
{
  "error": "A project name is required"
}
```

**500 - Database error**

```json
{
  "error": "Database operation failed"
}
```

## 5. Recent Analytics Events

### Endpoint

```http
GET /api/recent-events
```

### Description

Retrieves recently recorded visitor activity, ordered from newest to oldest.

### Query Parameters

| Parameter | Default | Allowed range |
| --------- | ------: | ------------: |
| `limit`   |      20 |          1–50 |

### Example Request

```text
http://127.0.0.1:5000/api/recent-events?limit=10
```

### Successful Response (200)

```json
{
  "events": [
    {
      "event_type": "page_view",
      "page_path": "/index.html",
      "project_name": null,
      "created_at": "2026-11-24 10:30:00"
    },
    {
      "event_type": "project_view",
      "page_path": "/projects.html",
      "project_name": "Portfolio Analytics Platform",
      "created_at": "2026-11-24 10:25:00"
    }
  ]
}
```

### Possible Error Response (400)

```json
{
  "error": "Invalid limit"
}
```

### Possible Error Response (500)

```json
{
  "error": "Unable to retrieve recent events"
}
```

The API automatically limits the requested number of events to between 1 and 50.

## 6. Daily Analytics

### Endpoint

```http
GET /api/analytics
```

### Description

Retrieves daily portfolio activity for a selected reporting period.

The endpoint calculates:

- Page views.
- Unique visitors.
- Project views.
- CV downloads.

It also includes dates with zero activity so that dashboard charts can display continuous date ranges.

### Query Parameters

| Parameter | Default | Supported values |
| --------- | ------: | ---------------- |
| `days`    |       7 | 7, 30 or 90      |

### Example Requests

**Last 7 days**

```text
http://127.0.0.1:5000/api/analytics?days=7
```

**Last 30 days**

```text
http://127.0.0.1:5000/api/analytics?days=30
```

**Last 90 days**

```text
http://127.0.0.1:5000/api/analytics?days=90
```

### Successful Response (200)

```json
{
  "period_days": 7,
  "daily_activity": [
    {
      "date": "2026-11-18",
      "page_views": 12,
      "unique_visitors": 8,
      "project_views": 5,
      "cv_downloads": 2
    },
    {
      "date": "2026-11-19",
      "page_views": 0,
      "unique_visitors": 0,
      "project_views": 0,
      "cv_downloads": 0
    }
  ]
}
```

### Possible Error Responses

**400 - Invalid parameter**

```json
{
  "error": "Invalid days parameter"
}
```

**400 - Unsupported reporting period**

```json
{
  "error": "Days must be 7, 30 or 90"
}
```

**500 - Database error**

```json
{
  "error": "Unable to retrieve analytics data"
}
```

## 7. Database Integration

The API uses SQLite for persistent data storage.

The database connection is configured using Python's built-in `sqlite3` library.

Database location:

```text
backend/database.db
```

Main database tables include:

### portfolio_stats

Stores aggregated portfolio statistics.

Fields used by the API:

- `id`
- `total_visitors`
- `cv_downloads`
- `project_views`

### analytics_events

Stores individual visitor activity.

Fields used by the API:

- `event_type`
- `visitor_id`
- `page_path`
- `project_name`
- `created_at`

Database transactions are committed after successful event recording. Failed database operations trigger a rollback.

## 8. CORS Configuration

The Flask backend includes Cross-Origin Resource Sharing (CORS) configuration.

Requests are permitted from the configured development origins and the portfolio's GitHub Pages origin.

Allowed origins include:

- `http://127.0.0.1:5500`
- `http://localhost:5500`
- `http://127.0.0.1:5000`
- `http://localhost:5000`
- `https://mbathathabangpaul-crypto.github.io`

The backend supports:

- GET
- POST
- OPTIONS

Allowed request headers include `Content-Type`.

## 9. Testing the API

The endpoints can be tested using PowerShell, a browser, or an API testing application.

### Test Portfolio Statistics

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/stats"
```

### Test Recent Events

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/recent-events?limit=10"
```

### Test Daily Analytics

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/analytics?days=7"
```

### Test Event Recording

```powershell
$body = @{
    event_type = "page_view"
    visitor_id = "test_visitor_001"
    page_path = "/index.html"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:5000/api/events" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

## 10. Error Handling

The API uses standard HTTP status codes.

| Status Code | Meaning                               |
| ----------- | ------------------------------------- |
| 200         | Request successful                    |
| 201         | Event successfully created            |
| 204         | OPTIONS request completed             |
| 400         | Invalid request                       |
| 404         | Requested statistics record not found |
| 500         | Internal database or server error     |

Error responses are returned in JSON format.

## 11. Security and Reliability

The API includes several basic safeguards:

- SQL queries use parameterized values.
- Event types are validated.
- Visitor IDs are required.
- Project names are required for project-view events.
- Database transactions support rollback.
- CORS restricts browser access to configured origins.

Further improvements could include authentication, rate limiting, stronger visitor validation, and production-grade error monitoring.

## 12. Future Enhancements

Potential API improvements include:

- Additional analytics endpoints.
- Advanced visitor reporting.
- Project-specific analytics.
- Exporting analytics reports.
- Authentication and authorization.
- Cloud-based database integration.
- API versioning.

---

**Project:** Portfolio Analytics Platform  
**API Framework:** Flask  
**Programming Language:** Python  
**Database:** SQLite  
**API Architecture:** REST  
**Response Format:** JSON  
**Documentation:** API Documentation
