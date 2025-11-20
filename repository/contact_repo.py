import pandas as pd
from pandas.errors import ParserError, EmptyDataError
from entity import  contact as ct

file_path = "./files/contact.csv"

def get_csv_file_data_contact():
    global file_path
    try:
        return pd.read_csv(file_path,dtype={'id': 'int64', 'phone_number': 'str'})
    except FileNotFoundError as e :
        raise Exception("CsvError: فایل contacts.csv پیدا نشد") from e
    except (ParserError, EmptyDataError,UnicodeDecodeError,ValueError) as e:
        raise Exception(f"CsvError: خطا در خواندن contacts.csv: {e}") from e

def create_contact_from_row(row) :
    if not row.empty:
        # Create a contact object for the matching row
        ct.id, ct.name, ct.phone_number, ct.email, ct.address = row.iloc[0]
        contact = {int(ct.id): {
            "name": ct.name,
            "phone_number": ct.phone_number,
            "email": ct.email,
            "address": ct.address
        }
        }
        return contact
    else:
        return None

def exist_contact_by_phone_number(phone_number):
    # get the CSV file
    data = get_csv_file_data_contact()

    # Find the row with the matching phone number
    row = data.query("phone_number == @phone_number")

    if not row.empty:
        return True,create_contact_from_row(row)
    else:
        return False,None

def create_or_update_contact_by_phone_number(id,name,phone_number,email,address):
    data = get_csv_file_data_contact()
    is_exist,contact = exist_contact_by_phone_number(phone_number)
    if is_exist:
        data.loc[data['phone_number'] == phone_number,
        ['name', 'phone_number', 'email', 'address']] = [name, phone_number, email, address]
    else:
        new_contact = {
            'id': data["id"].max() + 1,
            'name': name,
            'phone_number': phone_number,
            'email': email,
            'address': address
        }
        data = pd.concat([data, pd.DataFrame([new_contact])], ignore_index=True)
    data.to_csv(file_path, index=False)
    return True


def get_all_contacts():
    contacts = []
    # get the CSV file
    data = get_csv_file_data_contact()

    # Iterate over each row in the CSV file
    for row in data.itertuples(index=False):
        # Create a contact object for each row
        ct.id, ct.name, ct.phone_number, ct.email, ct.address = row
        contact = {ct.id : {
            "name": ct.name,
            "phone_number": ct.phone_number,
            "email": ct.email,
            "address": ct.address
        }
        }
        contacts.append(contact)

    return contacts

def get_contact_by_phone_number(phone_number):
    # get the CSV file
    data = get_csv_file_data_contact()

    # Find the row with the matching phone number
    row = data.query("phone_number == @phone_number")

    return create_contact_from_row(row)


def get_contact_by_id(id):
    # get the CSV file
    data = get_csv_file_data_contact()

    # Find the row with the matching phone number
    row = data.query("id == @id")

    return create_contact_from_row(row)

def delete_contact_by_phone_number(phone_number):
    # get the CSV file
    data = get_csv_file_data_contact()

    # Find the row with the matching phone number
    row = data.query("phone_number == @phone_number")

    if not row.empty:
        # Delete the row from the DataFrame
        data = data.drop(row.index)

        # Save the updated DataFrame back to the CSV file
        data.to_csv(file_path, index=False)

        return True
    else:
        return False

def delete_contact_by_id(id):
    # get the CSV file
    data = get_csv_file_data_contact()

    # Find the row with the matching phone number
    row = data.query("id == @id")

    if not row.empty:
        # Delete the row from the DataFrame
        data = data.drop(row.index)

        # Save the updated DataFrame back to the CSV file
        data.to_csv(file_path, index=False)
        return True
    else:
        return False
