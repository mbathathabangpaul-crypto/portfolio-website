# Portfolio Analytics Platform

A Python-powered portfolio analytics platform built with Flask, SQLite, HTML, CSS and JavaScript. The application tracks portfolio activity and presents key engagement metrics through an interactive analytics dashboard.

## Project Overview

The Portfolio Analytics Platform collects and analyses visitor activity across a personal portfolio website.

It records events such as page views, CV downloads and project views, stores the information in an SQLite database, and provides API endpoints that supply data to the dashboard.

The goal is to demonstrate practical skills in backend development, database management, API development, data analytics, testing and dashboard design.

## Key Features

- **Visitor Analytics:** Tracks portfolio page views and unique visitors.
- **CV Download Tracking:** Records CV download events.
- **Project Engagement:** Tracks views of individual projects.
- **Interactive Dashboard:** Displays analytics through a clean, modern interface.
- **REST API:** Provides endpoints for retrieving statistics and activity data.
- **SQLite Database:** Stores analytics events and portfolio statistics.
- **Database Backups:** Includes database backup and recovery functionality.
- **Automated Testing:** Uses pytest to test application functionality.

## Live Website

**Portfolio:** [https://mbathathabangpaul-crypto.github.io/portfolio-website/]

**GitHub Repository:**

[https://github.com/mbathathabangpaul\-crypto/portfolio\-website](https://github.com/mbathathabangpaul-crypto/portfolio-website)

## Technology Stack

| Technology   | Purpose                                      |
| ------------ | -------------------------------------------- |
| Python       | Backend development and analytics logic      |
| Flask        | REST API and application server              |
| SQLite       | Database storage                             |
| HTML5        | Dashboard structure                          |
| CSS3         | Dashboard styling                            |
| JavaScript   | Dashboard interactions and API communication |
| Pytest       | Automated testing                            |
| Git & GitHub | Version control and project management       |

## Project Structure

```text
Newone/
│
├── backend/
│   ├── app.py
│   └── database.db
│
├── tests/
│   ├── test_app.py
│   ├── test_database.py
│   └── test_database_backup.py
│
├── docs/
│   ├── RUNNING_THE_PROJECT.md
│   ├── DATABASE_BACKUP.md
│   ├── PROJECT_ARCHITECTURE.md
│   ├── API_DOCUMENTATION.md
│   ├── TESTING_GUIDE.md
│   ├── CHANGELOG.md
│   ├── CONTRIBUTING.md
│   ├── SECURITY.md
│   ├── INSTALLATION.md
│   └── TROUBLESHOOTING.md
│
├── dashboard.html
├── dashboard.css
├── dashboard.js
└── README.md
```

_Note: folder structure will be adjusted based on added files/folders_

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd Newone
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install flask flask-cors pytest
```

### 6. Start the backend

```bash
python backend/app.py
```

The Flask application runs locally at:

`http://127.0.0.1:5000`

### 7. Open the dashboard

Open `dashboard.html` in your browser.

## API Endpoints

| Method  | Endpoint             | Description                    |
| ------- | -------------------- | ------------------------------ |
| GET     | `/api/stats`         | Retrieves portfolio statistics |
| POST    | `/api/events`        | Records portfolio activity     |
| GET     | `/api/recent-events` | Retrieves recent activity      |
| GET     | `/api/analytics`     | Retrieves daily analytics      |
| OPTIONS | `/api/events`        | Handles preflight requests     |

For detailed request formats and responses, see [API Documentation](docs/API_DOCUMENTATION.md).

## Running Tests

Run the complete test suite from the project root:

```bash
python -m pytest tests/ -v
```

For additional testing instructions, see [Testing Guide](docs/TESTING_GUIDE.md).

## Documentation

Detailed project documentation is available in the `docs/` directory.

- [Installation Guide](docs/INSTALLATION.md)
- [Running the Project](docs/RUNNING_THE_PROJECT.md)
- [Project Architecture](docs/PROJECT_ARCHITECTURE.md)
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Database Backup and Recovery](docs/DATABASE_BACKUP.md)
- [Testing Guide](docs/TESTING_GUIDE.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Security Policy](docs/SECURITY.md)
- [Contributing Guidelines](docs/CONTRIBUTING.md)
- [Changelog](docs/CHANGELOG.md)

## Future Improvements

Potential enhancements include:

- User authentication and access control.
- More advanced analytics and reporting.
- Cloud database integration.
- Automated scheduled backups.
- Improved deployment and monitoring.
- Additional dashboard visualisations.

## Project Purpose

This project demonstrates the practical application of software engineering and data analytics concepts through a working portfolio analytics platform.

It brings together backend development, API integration, database design, event tracking, data analysis and visual reporting in one project.

---

**Built with Python, Flask, SQLite and JavaScript.**
