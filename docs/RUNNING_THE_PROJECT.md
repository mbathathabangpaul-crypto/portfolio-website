# Running the Project

## 1. Project Overview

This project is a Data Engineering Portfolio Analytics Platform developed using Python, Flask, SQLite, HTML, CSS, and JavaScript.

It provides an analytics dashboard for tracking portfolio activity, including page views, project views, CV downloads, and visitor activity.

## 2. Prerequisites

Before running the project, ensure you have:

- Python 3.12 or later
- Visual Studio Code
- Git (optional)

## 3. Project Structure

```text
Newone/
│
├── backend/
│   └── app.py
│
├── tests/
│   ├── test_app.py
│   ├── test_database.py
│   └── test_database_backup.py
│
├── docs/
│   └── RUNNING_THE_PROJECT.md
│
├── dashboard.html
├── dashboard.css
└── dashboard.js
```

## 4. Install Dependencies

Open the VS Code terminal and navigate to the project directory.

Install the required dependencies:

```powershell
python -m pip install flask flask-cors pytest
```

## 5. Start the Application

From the main project directory, run:

```powershell
python backend/app.py
```

The Flask application should start on:

http://127.0.0.1:5000

## 6. Open the Dashboard

Open your browser and navigate to:

http://127.0.0.1:5000

If your application serves the dashboard from a different route, use the route configured in `backend/app.py`.

## 7. Run Automated Tests

From the project root directory, execute:

```powershell
python -m pytest tests/ -v
```

This runs the automated tests and displays their results.

## 8. Troubleshooting

### Application does not start

- Confirm Python is installed.
- Check that all required dependencies are installed.
- Verify that port 5000 is available.

### Database errors

- Confirm the database configuration is correct.
- Check that the application has permission to access its database.
- Review the application terminal for error messages.

### Dashboard does not load

- Confirm the Flask application is running.
- Check the browser URL.
- Check the Flask terminal for errors.

## 9. Project Maintenance

Keep the project organized by:

- Running automated tests after code changes.
- Maintaining database backups.
- Updating documentation when application functionality changes.
- Keeping dependencies up to date.

---

**Project:** Portfolio Analytics Platform  
**Documentation:** Running the Project  
**Technology:** Python, Flask, SQLite, HTML, CSS and JavaScript
