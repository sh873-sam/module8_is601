# Module 8 - FastAPI Calculator

This project is a FastAPI-based calculator web application built for Module 8. It includes a working frontend, backend API routes, automated tests, logging, Docker support, and a GitHub Actions workflow.

## Features

- Add, subtract, multiply, and divide operations
- FastAPI backend
- HTML frontend
- Logging in the application
- Unit tests
- Integration tests
- End-to-end tests with Playwright
- GitHub Actions CI workflow
- Dockerfile included

## Project Structure

```text
module8_is601/
├── app/
│   ├── __init__.py
│   └── operations.py
├── templates/
│   └── index.html
├── tests/
│   ├── unit/
│   │   └── test_operations.py
│   ├── integration/
│   │   └── test_api.py
│   └── e2e/
│       └── test_e2e.py
├── .github/
│   └── workflows/
│       └── test.yml
├── main.py
├── requirements.txt
├── Dockerfile
├── pytest.ini
├── .gitignore
└── README.md



1. Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate

2. Install dependencies
pip install -r requirements.txt
playwright install

3. Run the FastAPI Application
uvicorn main:app --reload

4.Open the browser and go to: http://127.0.0.1:8000

How to run unit tests: python -m pytest tests/unit/
How to run integration tests: python -m pytest tests/integration/
Make sure the app is running first and run end to end tests: python -m pytest tests/e2e/
