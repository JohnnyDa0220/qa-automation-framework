import pytest
from playwright.sync_api import sync_playwright


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        help="Browser: chromium | firefox | webkit"
    )
    parser.addoption(
        "--headed",
        action="store_true",
        help="Run in headed mode"
    )


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, request):
    browser_name = request.config.getoption("--browser")
    headed = request.config.getoption("--headed")

    browser_type = getattr(playwright_instance, browser_name)
    browser = browser_type.launch(headless=not headed)

    yield browser
    browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context(record_video_dir="videos/")
    page = context.new_page()
    yield page
    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            page.screenshot(path="screenshots/failure.png", full_page=True)