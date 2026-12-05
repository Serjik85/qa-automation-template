# QA Automation Starter Template
[![QA Automation CI](https://github.com/Serjik85/qa-automation-template/actions/workflows/tests.yml/badge.svg)](https://github.com/Serjik85/qa-automation-template/actions/workflows/tests.yml)
[![Allure Report](https://img.shields.io/badge/Allure-Live_Report-brightgreen)](https://serjik85.github.io/qa-automation-template/)

A cross-platform UI test automation framework built with Python, Selenium WebDriver, Pytest, and Allure.

Designed as a reusable starting point for scalable test automation projects.

## Features

- Page Object Model (POM)
- Reusable BasePage with explicit waits
- Chrome, Firefox, and Edge support
- Headless browser execution
- Parallel testing with pytest-xdist
- Environment-based configuration
- Automatic screenshots on test failure
- Allure reporting
- Ruff linting and formatting
- GitHub Actions CI
- Shared PyCharm run configurations
- Reproducible dependency management with uv

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Programming language |
| uv | Dependency management |
| Selenium | Browser automation |
| Pytest | Test execution |
| pytest-xdist | Parallel execution |
| Allure | Test reporting |
| python-dotenv | Environment configuration |
| Ruff | Linting and formatting |
| GitHub Actions | Continuous integration |

## Project Structure

```
qa-automation-practice/
├── .github/
│   └── workflows/
│       └── tests.yml
├── .idea/
│   └── runConfigurations/
├── scripts/
│   └── open_report.py
├── src/
│   └── qa_automation_practice/
│       ├── pages/
│       │   ├── base_page.py
│       │   └── login_page.py
│       ├── utils/
│       └── settings.py
├── tests/
│   └── test_login.py
├── .env.example
├── .gitignore
├── .python-version
├── conftest.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Prerequisites

- Git
- uv
- A supported browser
- Java and Allure CLI (optional, for viewing Allure reports)

## Getting Started

Clone the repository and navigate to the project directory.

Install Python and project dependencies:

```bash
uv python install 3.11
uv sync --locked
```

Create a local environment configuration.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

Update the `.env` file with your test environment settings.

## Environment Variables

| Variable | Description |
|---|---|
| BASE_URL | Application under test |
| TEST_USERNAME | Test account username |
| TEST_PASSWORD | Test account password |
| DEFAULT_TIMEOUT | Explicit wait timeout in seconds |

Never commit real credentials or the `.env` file.

## Running Tests

Run all tests:

```bash
uv run pytest
```

Run tests in headless mode:

```bash
uv run pytest --headless
```

Run tests in parallel:

```bash
uv run pytest -n 2
```

Run tests in a specific browser:

```bash
uv run pytest --browser=chrome
uv run pytest --browser=firefox
uv run pytest --browser=edge
```

The selected browser must be installed.

## Allure Reporting

Execute tests and collect Allure results:

```bash
uv run pytest --alluredir=allure-results --clean-alluredir
```

Open the report:

```bash
uv run python scripts/open_report.py
```

Java and Allure CLI must be installed, and Allure must be available in PATH.

Screenshots are automatically captured when test assertions or test execution fail and attached to the Allure results.

## Code Quality

Check code:

```bash
uv run ruff check .
```

Automatically fix supported linting issues:

```bash
uv run ruff check . --fix
```

Check formatting:

```bash
uv run ruff format --check .
```

Format code:

```bash
uv run ruff format .
```

## Continuous Integration

GitHub Actions is configured to run:

- Ruff linting and formatting checks
- Chrome headless tests
- Parallel test execution
- Test artifact collection

The CI matrix targets Windows, macOS, and Ubuntu.

Allure results and available failure screenshots are retained as workflow artifacts for 14 days.

## PyCharm Integration

Shared run configurations:

- **Run All Tests**
- **Open Allure Report**

Configure the project's Python interpreter to use the local `.venv` environment before running either configuration.

## Using This Template

1. Create a new repository from this template.
2. Clone your new repository.
3. Install dependencies using uv.
4. Configure your environment variables

## Platform Compatibility

| Platform | Status |
|---|---|
| Windows | Verified locally and in CI |
| macOS | Verified in CI |
| Ubuntu | Verified in CI |