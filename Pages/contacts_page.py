import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from Pages.base_page import BasePage


class ContactsPage(BasePage):
    CONTACTS_LINK = (By.CSS_SELECTOR, "[href='/contacts']")
    CONTACTS_CARDS = (By.CLASS_NAME, "contact-item_card__2SOIM")
    EDIT_BUTTON = (By.XPATH, "//button[text()='Edit']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Save']")
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='desc']")
    DETAILS_CARD = (By.CLASS_NAME, "contact-item-detailed_card__50dTS")
    REMOVE_BUTTON = (By.XPATH, "//button[.='Remove']")

    def open_contact_list(self):
        self.click(self.CONTACTS_LINK)
        WebDriverWait(self.driver, 10).until(EC.url_contains("/contacts"))
        time.sleep(1)

    def get_contact_card(self, phone):
        return self.find(self.get_card_locator(phone))

    def get_contact_cards_number(self):
        self.driver.implicitly_wait(0)
        try:
            return len(self.driver.find_elements(*self.CONTACTS_CARDS))
        finally:
            self.driver.implicitly_wait(20)

    def wait_for_cards_count(self, expected, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_contact_cards_number() == expected
        )

    def contact_cards_visible(self, phone):
        locator = self.get_card_locator(phone)
        element = WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(locator))
        return element.is_displayed()

    def open_contact_details_card(self, phone):
        self.click(self.get_card_locator(phone))

    @staticmethod
    def get_card_locator(phone):
        return By.XPATH, f"//h3[contains(text(), '{phone}')]"

    def open_edit_contact_mode(self):
        self.click(self.EDIT_BUTTON)

    def set_edit_mode(self, locator, value):
        self.fill(locator, value)

    def submit_edit(self):
        self.click(self.SAVE_BUTTON)
        time.sleep(1)

    def contact_name_updated(self):
        card = self.find((By.CSS_SELECTOR, ".contact-item-detailed_card__50dTS h2"))
        return card.text.split()[0]

    def contact_last_name_updated(self):
        card = self.find((By.CSS_SELECTOR, ".contact-item-detailed_card__50dTS h2"))
        return card.text.split()[1]

    def contact_email_updated(self):
        card = self.find(self.DETAILS_CARD)
        return card.text.split()[3]

    def open_first_contact(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: self.get_contact_cards_number() > 0
        )
        self.driver.find_elements(*self.CONTACTS_CARDS)[0].click()

    def remove_current_contact(self):
        self.click(self.REMOVE_BUTTON)

    def remove_all_contacts(self):
        while self.get_contact_cards_number() > 0:
            count = self.get_contact_cards_number()
            self.open_first_contact()
            self.remove_current_contact()
            self.open_contact_list()
            self.wait_for_cards_count(count - 1)