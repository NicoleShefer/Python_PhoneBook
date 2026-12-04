from faker import Faker

from Models.Contact import Contact
from Pages.add_contact_page import ContactPage
from Pages.contacts_page import ContactsPage

fake = Faker()


def create_contact():
    return Contact(
        fake.first_name(),
        fake.last_name(),
        fake.numerify("05########"),
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2)
    )


def test_remove_contact(authenticated_client):
    contact_page = ContactPage(authenticated_client)
    contacts_page = ContactsPage(authenticated_client)

    contact_page.create_contact_steps(create_contact())

    contacts_page.open_contact_list()
    count_before = contacts_page.get_contact_cards_number()
    assert count_before >= 1, "Контакт не появился в списке после создания"

    contacts_page.open_first_contact()
    contacts_page.remove_current_contact()
    contacts_page.open_contact_list()

    contacts_page.wait_for_cards_count(count_before - 1)
    assert contacts_page.get_contact_cards_number() == count_before - 1


def test_remove_all_contact(ensure_min_contacts):
    contacts_page = ContactsPage(ensure_min_contacts)

    contacts_page.open_contact_list()
    contacts_page.remove_all_contacts()

    assert contacts_page.get_contact_cards_number() == 0