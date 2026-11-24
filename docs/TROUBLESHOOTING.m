# Troubleshooting Guide

## 1. Overview

This guide provides solutions to common problems encountered when installing, running, testing, and maintaining the Portfolio Analytics Platform.

The application uses Python, Flask, SQLite, HTML, CSS, and JavaScript.

## 2. Python Issues

### Python is not recognized

**Problem:** PowerShell cannot find the Python command.

**Solution:**

Check the installed Python version:

```powershell
python --version
```

Alternatively:

```powershell
py --version
```

If Python is installed but unavailable through the terminal, verify the Python installation path.

### Python dependencies are missing

**Problem:** An error indicates that a Python module cannot be found.

**Solution:**

Install the required dependencies:

```powershell
python -m pip install flask flask-cors pytest
```

## 3. Virtual Environment Issues

### Virtual environment activation fails

**Problem:** PowerShell prevents the activation script from running.

**Solution:**

Use Command Prompt:

```cmd
venv\Scripts\activate.bat
```

Alternatively, review the PowerShell execution policy before changing it.

### Wrong Python interpreter selected

**Problem:** VS Code uses a different Python installation from the one used to install dependencies.

**Solution:**

1. Open VS Code.
2. Press `CTRL + SHIFT + P`.
3. Search for `Python: Select Interpreter`.
4. Select the interpreter inside the project's virtual environment.

## 4. Flask Application Issues

### Flask application does not start

**Problem:** The backend fails to launch.

**Solution:**

Run:

```powershell
python backend/app.py
```

Check that Flask is installed and review the terminal error message.

### Port 5000 is already in use

**Problem:** Another process is using the application's port.

**Solution:**

Identify the process using port 5000 and stop it if appropriate, or configure the application to use another available port.

### Dashboard returns Not Found

**Problem:** The browser displays a 404 Not Found message.

**Solution:**

- Verify the URL.
- Confirm the Flask application is running.
- Check the routes configured in `backend/app.py`.
- Confirm that the frontend is being served through the correct server.

## 5. Database Issues

### Database file not found

**Problem:** The application cannot locate its SQLite database.

**Solution:**

Check that the database exists at:

```text
backend/database.db
```

The Flask application resolves this location relative to `app.py`.

### Database table does not exist

**Problem:** SQLite reports that a required table is missing.

**Solution:**

- Check the database initialization process.
- Verify that the required tables exist.
- Confirm that the application is connecting to the correct database.
- Review database initialization scripts.

### Database is locked

**Problem:** SQLite reports that the database is locked.

**Solution:**

- Check whether another process is accessing the database.
- Ensure database connections are closed properly.
- Avoid simultaneous conflicting write operations.
- Review transaction handling.

## 6. API Issues

### API returns 400 Bad Request

**Problem:** The API rejects an incoming request.

**Solution:**

Check that:

- The JSON body is valid.
- The event type is supported.
- A visitor ID is provided.
- A project name is provided for project-view events.
- The analytics reporting period is 7, 30, or 90 days.

### API returns 404 Not Found

**Problem:** The requested endpoint or statistics record cannot be found.

**Solution:**

Check the API URL and verify that the required statistics record exists in the database.

### API returns 500 Internal Server Error

**Problem:** The backend encounters an internal error.

**Solution:**

- Review the Flask terminal output.
- Check database connectivity.
- Verify database table structures.
- Review SQL queries.
- Inspect application logs.

## 7. CORS Issues

### Browser blocks an API request

**Problem:** The browser reports a Cross-Origin Resource Sharing error.

**Solution:**

Check that the frontend origin is included in `ALLOWED_ORIGINS` in `backend/app.py`.

Also verify that the browser request uses the correct API URL.

CORS configuration does not provide authentication or protect an API against all unauthorized requests.

## 8. Dashboard Issues

### Charts are not displaying

**Problem:** Dashboard charts appear blank.

**Solution:**

- Check the browser developer console.
- Verify that