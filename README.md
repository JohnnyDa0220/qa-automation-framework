# 📘 Playwright Automation Platform (Python)

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-1.58+-green.svg)](https://playwright.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-9.0+-red.svg)](https://pytest.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An enterprise-grade test automation framework demonstrating Web UI, API, and End-to-End (API → UI) testing using Playwright with Python. Follows industry-standard best practices including Page Object Model (POM), data-driven testing, CI/CD readiness, and Dockerized execution.

Perfect for real-world QA automation, portfolio showcases, interview discussions, and open-source contributions.

## 🚀 Features

- **UI Automation**: Cross-browser testing with Playwright (Chromium, Firefox, WebKit)
- **API Testing**: REST API validation using Requests
- **E2E Testing**: Combined API and UI flows
- **Data-Driven Testing**: JSON/CSV-based test data
- **Page Object Model**: Clean, maintainable code structure
- **Parallel Execution**: pytest-xdist for faster runs
- **Rich Reporting**: Allure reports with screenshots and videos
- **CI/CD Ready**: GitHub Actions integration
- **Docker Support**: Containerized execution
- **IDE Integration**: Works seamlessly in PyCharm and VSCode

## 🏗️ Project Architecture

```
playwright-automation/
│
├── .github/workflows/          # CI/CD pipeline (GitHub Actions)
├── playwright-python/          # Main Playwright + Pytest framework
│   ├── config/                 # Environment & configuration files
│   ├── pages/                  # Page Object Model classes
│   ├── tests/
│   │   ├── ui/                 # UI automation tests
│   │   ├── api/                # API automation tests
│   │   └── e2e/                # API → UI end-to-end tests
│   ├── test-data/              # JSON & CSV test data
│   ├── screenshots/            # Screenshots on failure
│   ├── videos/                 # Video recordings of test runs
│   ├── conftest.py             # Playwright & Pytest lifecycle hooks
│   ├── pytest.ini              # Pytest configuration
│   └── requirements.txt        # Python dependencies
│
├── robot-framework/            # Robot Framework (Keyword-driven tests)
│   ├── tests/                  # Robot test files
│   └── resources/              # Robot resources
│
├── Dockerfile                  # Docker configuration
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## 📋 Prerequisites

- **Python 3.10 or higher** (Download from [python.org](https://www.python.org/))
- **Git** (For cloning the repository)
- **Optional**: Docker for containerized runs

## 🛠️ Installation & Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/playwright-automation.git
cd playwright-automation
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv .venv
.\.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r playwright-python/requirements.txt
```

### Step 4: Install Playwright Browsers
```bash
playwright install
```
This downloads Chromium, Firefox, and WebKit browsers for testing.

## ▶️ Usage & Execution

### Running Tests from Command Line

#### Run All Tests
```bash
cd playwright-python
python -m pytest
```

#### Run Specific Test Categories
```bash
# UI Tests only
python -m pytest tests/ui/

# API Tests only
python -m pytest tests/api/

# E2E Tests only
python -m pytest tests/e2e/
```

#### Advanced Options
```bash
# Run in headed mode (visible browser)
python -m pytest --headed

# Run on specific browser
python -m pytest --browser firefox

# Run in parallel (requires pytest-xdist)
python -m pytest -n 3

# Run with specific markers
python -m pytest -m regression
```

### Running Tests in PyCharm

1. **Open Project**: Open the `playwright-automation` folder in PyCharm.
2. **Configure Interpreter**: Go to `File > Settings > Project > Python Interpreter`, select the `.venv` environment.
3. **Run Tests**:
   - Right-click on `playwright-python/tests/` and select `Run 'pytest in tests'`.
   - Or create a run configuration: `Run > Edit Configurations > Add > Python tests > pytest`, set target to `playwright-python/tests/`.
4. **View Results**: Results appear in the Run tool window. Screenshots/videos are saved in `playwright-python/screenshots/` and `videos/`.

### Running Tests in VSCode

1. **Open Project**: Open the `playwright-automation` folder in VSCode.
2. **Select Interpreter**: Press `Ctrl+Shift+P`, type "Python: Select Interpreter", choose `.venv`.
3. **Install Extensions**: Ensure "Python" and "Pytest" extensions are installed.
4. **Run Tests**:
   - Open Command Palette (`Ctrl+Shift+P`), type "Python: Run All Tests".
   - Or click the test icon in the sidebar, then run all or individual tests.
5. **Debug Tests**: Set breakpoints and use "Python: Debug All Tests" for step-through debugging.
6. **View Results**: Test results show in the Test Explorer. Artifacts are in `playwright-python/screenshots/` and `videos/`.

## 📊 Reporting

### Generate Allure Report
```bash
python -m pytest --alluredir=allure-results
allure serve allure-results
```

- **Screenshots**: Automatically captured on test failures
- **Videos**: Recorded for each test execution
- **HTML Report**: Interactive dashboard with test details

## 🐳 Docker Execution

### Build and Run
```bash
docker build -t playwright-automation .
docker run playwright-automation
```

Ensures environment-independent execution.

## 🤖 Robot Framework

Includes parallel Robot Framework implementation for keyword-driven testing.

### Run Robot Tests
```bash
cd robot-framework
robot tests/
```

## 📈 Test Coverage

### UI Automation
- Login scenarios (valid/invalid)
- Cross-browser compatibility
- Demo App: [The Internet](https://the-internet.herokuapp.com/login)

### API Automation
- Authentication endpoints
- Token validation
- Demo API: [ReqRes](https://reqres.in)

### E2E Testing
- API → UI integration flows

### Data-Driven Testing
- JSON/CSV data sources
- Positive/negative test cases

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋 Support

- Open an [issue](https://github.com/your-username/playwright-automation/issues) for bugs or feature requests
- Check [Playwright Docs](https://playwright.dev/python/docs/intro) for framework details

---

**Star this repo** ⭐ if you find it useful for your automation projects!

***

## 🐳 Docker Execution

### Build Docker Image

```bash
docker build -t playwright-python .
```

### Run Tests in Docker

```bash
docker run playwright-python
```

This ensures environment‑independent and CI/CD‑friendly execution.

***

## 🤖 Robot Framework

A parallel **Robot Framework + Selenium** implementation is included to demonstrate:

*   Keyword‑driven automation
*   Readable business‑friendly test cases
*   UI automation using SeleniumLibrary

### Run Robot Tests

```bash
cd robot-framework
robot tests
```

***

## 🎯 Key Highlights

*   ✅ Enterprise‑grade folder structure
*   ✅ Playwright Pytest custom lifecycle (no magic plugins)
*   ✅ Page Object Model (POM)
*   ✅ API + UI + E2E testing
*   ✅ Data‑driven tests
*   ✅ CI/CD & Docker ready
*   ✅ Robot Framework included
*   ✅ Interview‑ready demo project

***

## 📌 Author Notes

This project is intentionally designed to **mirror real-world QA automation frameworks** used in enterprise environments, focusing on **clarity, scalability, and maintainability** rather than fragile demo scripts.

It can be easily extended to:

*   Mobile automation (Appium)
*   Cloud execution
*   Microservices testing
*   Performance or accessibility testing

***