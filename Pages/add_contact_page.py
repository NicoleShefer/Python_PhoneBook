import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Pages.base_page import BasePage
import logging
from selenium.common.exceptions import TimeoutException

logger = logging.getLogger(__name__)

class ContactPage(BasePage):
    ADD_CONTACT_BUTTON = (By.CSS_SELECTOR, "[href='/add']")
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='description']")
    SAVE_BUTTON = (By.XPATH, "//button[contains(.,'Save')]")
    CONTACTS_CARDS = (By.CLASS_NAME, "contact-item_card__2SOIM")
    REMOVE_BUTTON = (By.XPATH, "//button[.='Remove']")

    def open_contact_form(self):
        self.click(self.ADD_CONTACT_BUTTON)

    def fill_first_name_field(self, first_name):
        self.fill(self.FIRST_NAME_INPUT, first_name)

    def fill_last_name_field(self, last_name):
        self.fill(self.LAST_NAME_INPUT, last_name)

    def fill_phone_field(self, phone):
        self.fill(self.PHONE_INPUT, phone)

    def fill_email_field(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_address_field(self, address):
        self.fill(self.ADDRESS_INPUT, address)

    def fill_description_field(self, description):
        self.fill(self.DESCRIPTION_INPUT, description)

    def fill_contact_form(self,contact):
        self.fill_first_name_field(contact.name)
        self.fill_last_name_field(contact.last_name)
        self.fill_phone_field(contact.phone)
        self.fill_email_field(contact.email)
        self.fill_address_field(contact.address)
        self.fill_description_field(contact.description)

    def submit_contact(self):
        self.click(self.SAVE_BUTTON)

    def contact_card_visible(self, phone):
        locator = (By.XPATH, f"//h3[contains(text(), '{phone}')]")
        element = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(locator)
        )
        return element.is_displayed()

    def open_contact_details_card(self, phone):
        card = self.driver.find_element(By.XPATH, f"//h3[contains(text(), '{phone}')]/..").click()

    def create_contact_steps(self, contact):
        logger.info(f"Creating contact: {contact.phone}")
        self.open_contact_form()
        self.fill_contact_form(contact)
        self.submit_contact()


    def open_first_contact(self):
        cards = self.driver.find_elements(*self.CONTACTS_CARDS)
        cards[0].click()

    def remove_all_contacts(self):
        while self.get_contact_cards_number() > 0:
            self.open_first_contact()
            self.remove_current_contact()

    def get_contact_cards_number(self):
        return len(self.driver.find_elements(*self.CONTACTS_CARDS))

    def remove_current_contact(self):
        self.click(self.REMOVE_BUTTON)
        time.sleep(1)

    def is_contact_card_present(self, phone, timeout=3):
        locator = (By.XPATH, f"//h3[contains(text(), '{phone}')]")
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False



