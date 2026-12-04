import logging

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Pages.base_page import BasePage

logger = logging.getLogger(__name__)

class LoginPage(BasePage):
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[name='login']")
    SIGN_OUT_BUTTON = (By.XPATH, "//*[text()='Sign Out']")

    def open_login_page(self):
        logger.info("Opening Login Page")
        self.click(self.LOGIN_LINK)

    def fill_email_field(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password_field(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.click(self.LOGIN_BUTTON)

    def is_sign_out_displayed(self):
        try:
            WebDriverWait(self.driver, timeout = 10).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BUTTON)
            )
            return True
        except TimeoutException:
            return False


    def get_alert_text(self):
        alert = WebDriverWait(self.driver, timeout = 10).until(
           expected_conditions.alert_is_present()
        )
        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()