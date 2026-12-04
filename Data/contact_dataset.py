import pytest

from Pages.faker_example import fake

PHONE_ALERT_TEXT = "Phone not valid: Phone number must contain only digits! And length min 10, max 15!"
EMAIL_ALERT_TEXT = "Email not valid: Email address is not valid!"

INVALID_CONTACT_FIELD = [
    pytest.param("phone", "1234", PHONE_ALERT_TEXT, id="phone_too_short"),
    pytest.param("phone", fake.numerify("#" * 20), PHONE_ALERT_TEXT, id="phone_too_long"),
    pytest.param("phone", "djfhbdkjfgkldfkl", PHONE_ALERT_TEXT, id="phone_has_letters"),
    pytest.param("email", "djfhbdkjfgkldfkl", EMAIL_ALERT_TEXT, id="email_is_invalid"),
]