# Portfolio Analytics Platform - User Guide

## 1. Introduction

This guide explains how to navigate and use the Portfolio Analytics Platform.

The application provides a personal portfolio website supported by a Flask backend and SQLite database. It also includes an analytics dashboard that monitors visitor activity and portfolio engagement.

## 2. Accessing the Portfolio

The portfolio can be accessed through its deployed website URL.

When running the project locally, open the portfolio using the configured local frontend setup.

Visitors can explore the portfolio, review projects and access the available CV download functionality.

## 3. Navigating the Portfolio

The portfolio provides access to the following information:

- Personal introduction and professional background.
- Technical skills and technologies.
- Projects and practical experience.
- Education and certifications.
- CV download functionality.
- Contact information.

## 4. Analytics Dashboard

The application includes an analytics dashboard accessible through `dashboard.html`.

The dashboard communicates with the Flask backend to retrieve portfolio engagement statistics.

The dashboard provides information about:

- Total visitors.
- CV downloads.
- Project views.
- Visitor activity.
- Recent analytics events.
- Analytics trends over selected reporting periods.

## 5. Understanding Portfolio Statistics

The application maintains three primary portfolio statistics.

### 5.1 Total Visitors

Represents the number of unique visitors recorded by the application.

### 5.2 CV Downloads

Tracks the number of CV download events recorded by the analytics system.

### 5.3 Project Views

Tracks interactions with individual portfolio projects.

These statistics are maintained in the `portfolio_stats` database table.

## 6. Understanding Visitor Activity

The application records visitor interactions in the `analytics_events` database table.

Three event types are supported:

| Event Type | Description |
|---|---|
| `page_view` | Records a portfolio page visit. |
| `cv_download` | Records a CV download interaction. |
| `project_view` | Records a project interaction. |

Each event can contain:

- Visitor identifier.
- Page path.
- Project name.
- Event type.
- Event timestamp.

This information supports historical analytics and engagement reporting.

## 7. Analytics Reporting Periods

The analytics API supports three reporting periods:

- 7 days.
- 30 days.
- 90 days.

These periods allow portfolio activity to be reviewed over different time ranges.

The selected reporting period is supplied through the analytics API.

## 8. API Endpoints

The Flask backend provides the following endpoints:

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/stats` | GET | Retrieves portfolio statistics. |
| `/api/events` | POST | Records visitor activity. |
| `/api/recent-events` | GET | Retrieves recent analytics events. |
| `/api/analytics` | GET | Retrieves analytics for a selected reporting period. |

## 9. Understanding the Data

The application uses SQLite to store portfolio analytics information.

Two primary tables support the analytics functionality:

- `portfolio_stats`: Stores aggregated portfolio statistics.
- `analytics_events`: Stores individual visitor interactions.

The database allows the application to maintain historical event records while providing summary statistics for dashboard reporting.

## 10. Using the Application Responsibly

Users should:

- Use the portfolio website for its intended purpose.
- Avoid submitting unnecessary personal information.
- Understand that visitor interactions may be recorded for analytics.
- Keep the application and its dependencies updated.
- Protect access to the backend and database.
- Avoid modifying database records manually.

## 11. Related Documentation

For additional technical information, refer to:

- `README.md` - Project overview and setup.
- `INSTALLATION.md` - Installation instructions.
- `DATABASE_GUIDE.md` - Database management.
- `DATABASE_SCHEMA.md` - Database structure.
- `DATABASE_BACKUP.md` - Backup and recovery.
- `API_DOCUMENTATION.md` - API endpoint documentation.
- `TESTING_GUIDE.md` - Automated testing.
- `TROUBLESHOOTING.md` - Common problems and solutions.

## 12. Summary

The Portfolio Analytics Platform combines a professional portfolio website with a backend analytics system.

It allows visitors to explore professional information and projects while providing portfolio engagement statistics through a dedicated dashboard.

The application uses Flask, SQLite and analytics event tracking to support visitor monitoring, CV download tracking and project engagement reporting.
