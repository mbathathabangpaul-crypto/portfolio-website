# Contributing Guidelines

## 1. Introduction

Thank you for your interest in contributing to the Portfolio Analytics Platform.

This document provides guidelines for developers who want to improve, maintain, or extend the project.

Contributions should focus on improving functionality, reliability, performance, security, and documentation.

## 2. Getting Started

Before contributing:

1. Ensure Python is installed.
2. Install Git.
3. Clone the project repository.
4. Open the project in Visual Studio Code.
5. Install the required Python dependencies.
6. Run the existing automated tests.

## 3. Project Setup

Install the required dependencies:

```powershell
python -m pip install flask flask-cors pytest
```

Run the application:

```powershell
python backend/app.py
```

Run automated tests:

```powershell
python -m pytest tests/ -v
```

## 4. Contribution Workflow

Follow these steps when making changes:

1. Review the existing project structure.
2. Identify the functionality that needs improvement.
3. Create a separate Git branch.
4. Implement the changes.
5. Run the automated tests.
6. Review the changes.
7. Submit a pull request.

## 5. Branch Naming Conventions

Use descriptive branch names.

Examples:

```text
feature/analytics-improvements
feature/dashboard-enhancements
fix/database-backup
fix/api-validation
docs/update-documentation
```

## 6. Coding Standards

Contributors should:

- Write readable and maintainable code.
- Use descriptive variable and function names.
- Follow Python naming conventions.
- Avoid unnecessary code duplication.
- Handle exceptions appropriately.
- Use parameterized SQL queries.
- Keep functions focused on specific responsibilities.
- Add comments where additional explanation is necessary.

## 7. Testing Requirements

Before submitting changes:

- Run the existing Pytest test suite.
- Add tests for new functionality.
- Verify database operations.
- Check API responses.
- Confirm existing functionality has not been broken.

Run:

```powershell
python -m pytest tests/ -v
```

All relevant tests should pass before submitting changes.

## 8. Documentation

Update project documentation whenever changes affect:

- Application functionality.
- API endpoints.
- Database structure.
- Installation instructions.
- Backup and recovery procedures.
- Testing procedures.

Documentation should remain accurate and easy to understand.

## 9. Pull Request Guidelines

Pull requests should include:

- A clear title.
- A description of the changes.
- The reason for the changes.
- Relevant test results.
- Screenshots for significant dashboard changes, where appropriate.

Keep contributions focused and avoid unrelated modifications.

## 10. Security Guidelines

Contributors should:

- Never commit passwords, API keys, or credentials.
- Avoid exposing sensitive visitor information.
- Validate incoming API requests.
- Use parameterized SQL queries.
- Protect database backup files.
- Review dependencies before introducing them.

## 11. Reporting Issues

When reporting an issue, include:

- A clear description of the problem.
- Steps to reproduce the issue.
- Expected behaviour.
- Actual behaviour.
- Relevant error messages.
- Screenshots where helpful.

## 12. Conclusion

Contributions help improve the quality, reliability, and maintainability of the Portfolio Analytics Platform.

Thank you for helping improve the project.

---

**Project:** Portfolio Analytics Platform  
**Contribution Process:** Git and GitHub  
**Testing Framework:** Pytest  
**Documentation:** Contributing Guidelines
