# Project Architecture

## 1. Overview

The Portfolio Analytics Platform is a web-based application designed to collect, process, store, and visualize portfolio activity.

The application follows a simple client-server architecture using Python, Flask, SQLite, HTML, CSS, and JavaScript.

## 2. Architecture Diagram

```text
          USER / VISITOR
                |
                v
        FRONTEND INTERFACE
       HTML + CSS + JavaScript
                |
                v
           FLASK BACKEND
             Python
                |
                v
           API ENDPOINTS
                |
                v
          SQLITE DATABASE
                |
                v
        ANALYTICS PROCESSING
                |
                v
         ANALYTICS DASHBOARD
          Charts and Metrics
```

## 3. Technology Stack

| Technology | Purpose                           |
| ---------- | --------------------------------- |
| Python     | Backend programming               |
| Flask      | Web application and API framework |
| SQLite     | Database storage                  |
| HTML       | Frontend structure                |
| CSS        | Dashboard styling                 |
| JavaScript | Frontend interactions             |
| Chart.js   | Data visualization, if configured |
| Pytest     | Automated testing                 |

## 4. Frontend Layer

The frontend provides the user interface.

It is responsible for:

- Displaying portfolio information.
- Showing analytics dashboard cards.
- Presenting charts and statistics.
- Communicating with backend API endpoints.
- Providing a responsive user experience.

Main files include:

- `dashboard.html`
- `dashboard.css`
- `dashboard.js`

## 5. Backend Layer

The backend is developed using Python and Flask.

Its responsibilities include:

- Handling incoming HTTP requests.
- Processing analytics events.
- Providing API endpoints.
- Communicating with the SQLite database.
- Returning structured data to the frontend.

Main application file:

`backend/app.py`

## 6. Database Layer

SQLite provides persistent storage for application data.

It stores information such as:

- Page views.
- Project views.
- CV downloads.
- Visitor activity.
- Daily analytics records.

The database allows the application to retrieve historical information for reporting.

## 7. Analytics Layer

The analytics layer processes stored activity and generates useful metrics.

Examples include:

- Total page views.
- Total project views.
- CV downloads.
- Unique visitors.
- Daily activity trends.

These metrics are made available to the dashboard through API endpoints.

## 8. API Communication

The frontend communicates with the Flask backend through HTTP requests.

The backend retrieves or processes the required information and returns responses, typically in JSON format.

Example endpoint:

```text
GET /api/analytics?days=7
```

This endpoint retrieves analytics information for a selected reporting period.

## 9. Testing Layer

Pytest is used to validate application functionality.

The test suite covers areas such as:

- API responses.
- Database operations.
- Analytics calculations.
- Database backup functionality.

Tests help identify problems before changes are introduced into the application.

## 10. Architecture Benefits

The architecture provides:

- Separation of frontend and backend responsibilities.
- Lightweight database management.
- Reusable API endpoints.
- Easier maintenance and troubleshooting.
- Automated testing.
- Opportunities for future scalability.

## 11. Future Improvements

Potential improvements include:

- Cloud database integration.
- Automated backup scheduling.
- Advanced analytics reporting.
- User authentication and authorization.
- Data visualization enhancements.
- Deployment to a cloud hosting platform.

---

**Project:** Portfolio Analytics Platform  
**Architecture:** Client-Server  
**Backend:** Python and Flask  
**Database:** SQLite  
**Frontend:** HTML, CSS and JavaScript
