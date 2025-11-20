from service import contact_service as cs
from service import user_service as us


current_user = {}
is_continue = True

def run():
    print("Welcome to the address book app!")
    global is_continue
    while is_continue:
        print("=======================")
        print("Please choose an option:")
        print("1. Login")
        print("2. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            login()
        elif choice == "2":
            is_continue = False

def login():
    global current_user
    user_name = input("Enter your username: ")
    password = input("Enter your password: ")
    valid_login, user = us.login(user_name, password)
    if valid_login:
        current_user = list(user.values())[0]
        if current_user["role"] == "user":
            user_menu()
        elif current_user["role"] == "admin":
            admin_menu()
    else:
        print("Invalid login")

def user_menu():
    global is_continue
    global current_user
    while is_continue:
        print("=======================")
        print("Please choose an option:")
        print("1. View contact by phone number")
        print("2. Update  contact information with phone number")
        print("3. create contact information with phone number")
        print("4. Delete contact information with phone number")
        print("5. View all contacts")
        print("9. Logout")
        choice = input("Enter your choice: ")
        if choice == "1":
            print("=======================")
            phone_number = input("Enter phone number: ")
            print(cs.get_contact_by_phone_number(phone_number))
        elif choice == "2" or choice == "3":
            print("=======================")
            print("Update contact information")
            name, phone_number, email, address = input("Enter  name, phone_number, email, address: ").split(",")
            print(cs.create_or_update_contact(0, name, phone_number, email, address))
        elif choice == "4":
            print("=======================")
            print("Delete contact information")
            phone_number = input("Enter phone number: ")
            print(cs.delete_contact_by_phone_number(phone_number))
        elif choice == "5":
            print("=======================")
            print("View all contacts")
        elif choice == "9":
            is_continue = False
            current_user = {}
        else:
            print("Invalid choice")


def admin_menu():
    global is_continue
    global current_user
    while is_continue:
        print("=======================")
        print("Please choose an option:")
        print("1. View contact by phone number")
        print("2. Update  contact information with phone number")
        print("3. create contact information with phone number")
        print("4. Delete contact information with phone number")
        print("5. View all contacts")
        print("6. View all users")
        print("7. Create user")
        print("8. Update user by user name")
        print("9. Delete user by user name")
        print("0. Logout")
        choice = input("Enter your choice: ")
        if choice == "1":
            print("=======================")
            phone_number = input("Enter phone number: ")
            print(cs.get_contact_by_phone_number(phone_number))
        elif choice == "2" or choice == "3":
            print("=======================")
            print("Update contact information")
            name, phone_number, email, address = input("Enter  name, phone_number, email, address: ").split(",")
            print(cs.create_or_update_contact(0, name, phone_number, email, address))
        elif choice == "4":
            print("=======================")
            print("Delete contact information")
            phone_number = input("Enter phone number: ")
            print(cs.delete_contact_by_phone_number(phone_number))
        elif choice == "5":
            print("=======================")
            print("View all contacts")
            print(cs.get_contacts())
        elif choice == "6":
            print("=======================")
            print("View all users")
            print(us.get_users())
        elif choice == "7" or choice == "8":
            print("=======================")
            print("Create user")
            user_name, password, role = input("Enter user_name, password, role: ").split(",")
            print(us.create_or_update_user(0,user_name, password, role))
        elif choice == "9":
            is_continue = False
            current_user = {}
        else:
            print("Invalid choice")



