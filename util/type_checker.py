import re


def is_int(value):
    if isinstance(value, int):
        raise ValueError("Value is an integer")
    return value

def is_str(value):
    if isinstance(value, str):
        raise ValueError("Value is a string")
    return value

def is_float(value):
    if isinstance(value, float):
        raise ValueError("Value is a float")
    return value

def is_email(value):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, value):
        raise ValueError("Value is not a valid email")
    return value

def is_phone_number(value):
    pattern = r'^\d{11}$'
    if not re.match(pattern, value):
        raise ValueError("Value is not a valid phone number")
    return value

def valid_strip_str(value):
    is_str(value)
    if value.strip() == "":
        raise ValueError("string نمی‌تواند خالی یا فقط شامل فاصله باشد.")
    return value

def valid_address(value):
    return valid_strip_str(value)

def valid_password(value):
    pattern = r'^[a-zA-Z0-9]{8,}$'
    if not re.match(pattern, value):
        raise ValueError("Value is not a valid password")
    return value