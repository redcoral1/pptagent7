# backend/app/api/

* [__init__.py](/files/backend/app/api/__init__.py.md) - Package init.
* [auth.py](/files/backend/app/api/auth.py.md) - Defines account registration, login, token renewal, logout, and password-reset API routes.
* [jobs.py](/files/backend/app/api/jobs.py.md) - Defines authenticated API routes for creating, listing, retrieving, reviewing, and exporting presentation jobs and their related data.
* [reviews.py](/files/backend/app/api/reviews.py.md) - Defines a legacy source-upload route that checks job ownership but reports that upload storage is unavailable, plus a health-check response route.
* [sources.py](/files/backend/app/api/sources.py.md) - Defines the authenticated API route for validating source-file uploads and recording their metadata against a presentation job.
