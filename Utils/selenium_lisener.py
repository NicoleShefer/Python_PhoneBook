import logging

from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

class EventSeleniumListener(AbstractEventListener):
    logger = logging.getLogger(__name__)

    def before_change_value_of(self, element, driver) -> None:
        self.logger.debug("Driver change_value_of: element=%s, driver=%s", element, driver)
        super().before_change_value_of(element, driver)

    def before_find(self, by, value, driver) -> None:
        self.logger.debug("Driver find: by=%s, value=%s, driver=%s", by, value, driver)
        super().before_find(by, value, driver)

    def on_exception(self, exception, driver) -> None:
        self.logger.error("WebDriver exception: %s, driver=%s", exception, driver)
        super().on_exception(exception, driver)

    def before_click(self, element, driver) -> None:
        self.logger.debug("Driver click: element=%s, driver=%s", element, driver)
        super().before_click(element, driver)

