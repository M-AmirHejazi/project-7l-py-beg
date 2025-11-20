from repository import contact_repo as cr
from util import type_checker as tc

def validation_contact(name, phone_number, email, address):
    is_valid = True
    try:
        if not name or not phone_number or not email or not address:
            raise ValueError("All fields are required")
        if not isinstance(name, str) or not isinstance(phone_number, str) or not isinstance(email, str) or not isinstance(address, str):
            raise ValueError("All fields must be strings")
        tc.is_phone_number(phone_number)
        tc.is_email(email)
    except ValueError as ve :
        print(f"name: {name}, phone_number: {phone_number}, email: {email}, address: {address} is not correct value")
        is_valid = False
    return is_valid

def create_or_update_contact(id, name, phone_number, email, address):
    if not validation_contact(name, phone_number, email, address):
        return False
    return cr.create_or_update_contact_by_phone_number(id,name,phone_number,email,address)


def get_contacts():
    return cr.get_all_contacts()

def get_contract_by_id(id):
    return cr.get_contact_by_id(id)

def get_contact_by_phone_number(phone_number):
    return cr.get_contact_by_phone_number(phone_number)

def delete_contact_by_id(id):
    return cr.delete_contact_by_id(id)

def delete_contact_by_phone_number(phone_number):
    try:
        tc.is_phone_number(phone_number)
        return cr.delete_contact_by_phone_number(phone_number)
    except ValueError as ve:
        print("is not correct phone number input")
        return False
