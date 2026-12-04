#class Contact:
    #def __init__(self, first_name, last_name, phone, email, address, description):
        #self.first_name = first_name
        #self.last_name = last_name
        #self.phone = phone
        #self.email = email
        #self.address = address
        #self.description = description

import dataclasses

@dataclasses.dataclass
class Contact:
    name: str
    last_name: str
    phone: str
    email: str
    address: str
    description: str















