# Security Policy

## 1. Overview

The Portfolio Analytics Platform is designed with basic security practices to protect application functionality, database integrity, and visitor information.

This document describes the current security measures and recommended improvements.

## 2. Supported Versions

Security improvements should be applied to the latest maintained version of the application.

| Version | Support                     |
| ------- | --------------------------- |
| 1.0.x   | Current development version |

## 3. API Security

The Flask backend implements several basic safeguards:

- Validates incoming JSON requests.
- Restricts accepted analytics event types.
- Requires a visitor ID when recording events.
- Requires project names for project-view events.
- Returns appropriate HTTP error codes.
- Uses controlled CORS origins.

## 4. Database Security

The application uses SQLite for persistent data storage.

Security practices include:

- Parameterized SQL queries.
- Database connection management.
- Transaction rollback after database errors.
- Database backup procedures.
- Controlled access to database files.

Parameterized SQL queries help reduce the risk of SQL injection.

## 5. Visitor Information and Privacy

The analytics platform records basic portfolio activity.

Examples include:

- Page views.
- Project views.
- CV downloads.
- Visitor identifiers.
- Page paths.
- Event timestamps.

Visitor identifiers should be handled responsibly.

The application should avoid collecting unnecessary personal information.

Analytics data should only be retained for legitimate application and reporting purposes.

## 6. Credential Management

Sensitive information must never be committed to GitHub.

Examples include:

- Database credentials.
- API keys.
- Passwords.
- Authentication tokens.
- Private configuration values.

Sensitive configuration should be stored outside source code.

A `.gitignore` file should exclude local secrets and sensitive files where appropriate.

## 7. CORS Configuration

The application maintains an allowed-origin list.

Only configured browser origins receive the relevant CORS response headers.

CORS is a browser access-control mechanism. It does not replace authentication or authorization.

## 8. Error Handling

The backend returns structured JSON error messages.

Database exceptions are logged by the Flask application.

Detailed internal error information should not be exposed to public users in production.

## 9. Backup Protection

Database backups are important because they contain stored analytics information.

Recommended safeguards:

- Restrict access to backup directories.
- Avoid committing database backups to public repositories.
- Maintain separate backup copies.
- Verify backup integrity.
- Test restoration procedures.
- Remove obsolete backups securely.

## 10. Recommended Security Improvements

Future security improvements include:

- API authentication and authorization.
- Rate limiting.
- HTTPS enforcement.
- Stronger visitor ID validation.
- Production-grade error monitoring.
- Security dependency scanning.
- Improved database access controls.
- Automated security testing.

## 11. Reporting Security Issues

Security issues should be reported privately to the project maintainer.

Avoid publishing sensitive vulnerability details before the issue has been investigated and addressed.

## 12. Conclusion

Security is an ongoing responsibility throughout the development lifecycle.

The Portfolio Analytics Platform will continue improving its security controls as new functionality is introduced.

---

**Project:** Portfolio Analytics Platform  
**Backend:** Python and Flask  
**Database:** SQLite  
**Security Documentation:** Version 1.0
