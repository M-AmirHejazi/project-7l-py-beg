from repository import user_repo as ur
from util import type_checker as tc


def validate_user(user_name,password,roll):
    is_valid = True
    try:
        if not user_name or not password or not roll:
            raise ValueError("All fields are required")
        tc.valid_password(password)
        if roll not in ur.all_rolls():
            raise ValueError("Invalid roll")
    except ValueError as e:
        print(f"is not valid input: {e}")
        is_valid = False
    return is_valid

def create_or_update_user(id,user_name,password,roll):
    if not validate_user(user_name,password,roll):
        return False
    return ur.create_or_update_user(id,user_name,password,roll)

def get_users():
    return ur.get_all_user()

def get_user_by_id(user_id):
    return ur.get_user_by_id(user_id)

def get_user_by_user_name(user_name):
    return ur.get_user_by_user_name(user_name)

def delete_user_by_id(user_id):
    return ur.delete_user_by_id(user_id)

def delete_user_by_user_name(user_name):
    return ur.delete_user_by_user_name(user_name)

def login(user_name,password):
    return ur.valid_user(user_name,password)

def get_all_rolls():
    return ur.all_rolls()