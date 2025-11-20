import pandas as pd
from pandas.errors import ParserError, EmptyDataError
from entity import user as u

file_path = "./files/user.csv"

def get_csv_file_user_data():
    global file_path
    try:
        return pd.read_csv(file_path,dtype={"id": "int64","user_name" :str,"role":str,"password":str})
    except FileNotFoundError as e :
        raise Exception("CsvError: فایل user.csv پیدا نشد") from e
    except (ParserError, EmptyDataError,UnicodeDecodeError,ValueError) as e:
        raise Exception(f"CsvError: خطا در خواندن user.csv: {e}") from e



def create_user_from_row(row):
    if not row.empty:
        u.id, u.user_name,u.password,u.role = row.iloc[0]
        user = { int(u.id):
            {
            "user_name": u.user_name,
            "role": u.role,
            "password": u.password
            }
        }
        return user
    else:
        return None

def exist_user_by_user_name(user_name):
    data = get_csv_file_user_data()

    row = data.query("user_name == @user_name")

    if not row.empty:
        return True,create_user_from_row(row)
    else:
        return False,None


def create_or_update_user(id,user_name,password,role):
    data = get_csv_file_user_data()
    is_exist,user = exist_user_by_user_name(user_name)
    if is_exist:
        data.loc[data["user_name"] == user_name, "password"] = password
        data.loc[data["user_name"] == user_name, "role"] = role
    else:
        new_user = {
            "id": data["id"].max() + 1,
            "user_name": user_name,
            "password": password,
            "role": role
        }
        data = pd.concat([data, pd.DataFrame([new_user])], ignore_index=True)
    data.to_csv(file_path,index=False)
    return True



def get_all_user():
    users = []
    for row in get_csv_file_user_data().itertuples(index=False):
        u.id, u.user_name, u.password, u.role = row
        user = {int(u.id):
            {
                "user_name": u.user_name,
                "role": u.role,
                "password": u.password
            }
        }
        users.append(user)
    return users

def get_user_by_id(id):
    data = get_csv_file_user_data()

    row = data.query("id == @id")

    return create_user_from_row(row)

def get_user_by_user_name(user_name):
    data = get_csv_file_user_data()

    row = data.query("user_name == @user_name")

    return create_user_from_row(row)

def delete_user_by_id(id):
    data = get_csv_file_user_data()

    data = data.query("id != @id")

    data.to_csv(file_path,index=False)

def delete_user_by_user_name(user_name):
    data = get_csv_file_user_data()

    data = data.query("user_name != @user_name")

    data.to_csv(file_path,index=False)




def valid_user(user_name,password):
    is_valid = False
    data = get_csv_file_user_data()

    row = data.query("user_name == @user_name and password == @password")

    if not row.empty:
        is_valid = True
        return is_valid,create_user_from_row(row)
    else:
        return is_valid,None

def all_rolls():
    data = get_csv_file_user_data()

    return data["role"].unique()
