import logging
import re
from datetime import datetime
from pathlib import Path
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from Pages.add_contact_page import ContactPage
from Pages.contacts_page import ContactsPage
from Pages.login_page import LoginPage
from Tests.test_edit_contact import create_contact
from Tests.test_login import VALID_EMAIL, VALID_PASSWORD
from Utils.logger_config import configure_logger
from Utils.selenium_lisener import EventSeleniumListener

configure_logger()
logger = logging.getLogger(__name__)

SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="browser to run tests on Chrome or Firefox"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="run browser without UI"
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    else:
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(20)
    if not headless:
        driver.maximize_window()
    driver.get("https://telranedu.pages.dev")

    yield EventFiringWebDriver(driver, EventSeleniumListener())

    logger.info("End browser")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def save_screenshot(request, driver):
    yield

    setup_report = getattr(request.node, "rep_setup", None)
    call_report = getattr(request.node, "rep_call", None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_name = re.sub(r'[<>:"/\\|?*]', "_", request.node.name)
    path = SCREENSHOTS_DIR / f"{safe_name}_{timestamp}.png"

    logger.error("Test failed: %s", request.node.nodeid)

    if driver.save_screenshot(str(path)):
        logger.info("Screenshot saved: %s", path)
        allure.attach.file(
            str(path),
            name="screenshot",
            attachment_type=allure.attachment_type.PNG
        )


@pytest.fixture
def authenticated_client(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()

    return driver


@pytest.fixture
def ensure_min_contacts(authenticated_client):
    contacts_page = ContactsPage(authenticated_client)
    contact_page = ContactPage(authenticated_client)

    contacts_page.open_contact_list()  # waits for login to finish by clicking the contacts link

    attempts = 0
    while contacts_page.get_contact_cards_number() < 1:
        attempts += 1
        if attempts > 3:
            pytest.fail("Failed to create a contact in ensure_min_contacts fixture")
        contact_page.create_contact_steps(create_contact())
        contacts_page.open_contact_list()

    return authenticated_client