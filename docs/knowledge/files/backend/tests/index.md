# backend/tests/

* [__init__.py](/files/backend/tests/__init__.py.md) - Package init.
* [conftest.py](/files/backend/tests/conftest.py.md) - This file configures backend pytest application and database fixtures, test-database preparation, and optional per-test time limits.
* [test_auth.py](/files/backend/tests/test_auth.py.md) - This file tests the authentication API’s signup, login, refresh-token, logout, password-reset, and protected-route behavior.
* [test_contract_journeys.py](/files/backend/tests/test_contract_journeys.py.md) - Tests authentication journeys, job-owner isolation, and the API health endpoint using FastAPI's test client.
* [test_jobs.py](/files/backend/tests/test_jobs.py.md) - This file tests authenticated job creation, job listing and filtering, and retrieval of an individual job.
* [test_sources.py](/files/backend/tests/test_sources.py.md) - This file tests authenticated job-source uploads and retrieval of job facts, template profiles, and storylines.
* [test_zz_api_smoke.py](/files/backend/tests/test_zz_api_smoke.py.md) - Smoke-tests app import and parameterless `/api` GET routes against the test app while blocking external network access.
