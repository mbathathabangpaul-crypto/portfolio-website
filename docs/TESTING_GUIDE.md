# Testing Guide

## 1. Overview

The Portfolio Analytics Platform uses automated and manual testing to verify that its components work correctly.

The testing process focuses on:

- Backend functionality.
- API endpoints.
- Database operations.
- Analytics calculations.
- Database backup and recovery.
- Application reliability.

## 2. Testing Framework

The project uses **Pytest**, a Python testing framework.

Pytest helps automate tests and identify errors before changes are introduced into the application.

## 3. Testing Environment

Required tools:

- Python 3.12 or later.
- Visual Studio Code.
- Pytest.
- Flask.
- SQLite.

Install the required packages:

```powershell
python -m pip install flask flask-cors pytest
```

## 4. Running Automated Tests

Open the VS Code terminal.

Navigate to the project root directory:

```powershell
cd "$HOME\Desktop\Newone"
```

Run all automated tests:

```powershell
python -m pytest tests/ -v
```

The command runs the test files inside the `tests` directory.

## 5. Individual Test Files

The project contains tests covering different application components.

### Application Tests

```powershell
python -m pytest tests/test_app.py -v
```
