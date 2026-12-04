import random
from Models.Contact import Contact
from Pages.add_contact_page import ContactPage
from Pages.faker_example import fake


def test_add_contact(authenticated_client):
    contact_page = ContactPage(authenticated_client)
    random_suffix = random.randint(10000, 99999)

    contact = Contact(
        "Nicole",
        "Shefer",
        f"05220{random_suffix}",
        f"test{random_suffix}@gmail.com",
        "Haifa",
        "QA",
    )

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)

def test_add_contact_empty_phone_negative(authenticated_client):
    contact_page = ContactPage(authenticated_client)
    contact = Contact(
        fake.first_name(),
        fake.last_name(),
        "",
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2)
    )
    contact_page.create_contact_steps(contact)
    assert contact_page.is_alert_visible()
    assert "Phone number must contain only digits" in contact_page.get_alert_text()
    contact_page.accept_alert()