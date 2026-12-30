"""Exercise 4: CSV files.

data/users.csv has the columns username, name, role, active.
The active column holds the text "yes" or "no".

read_users(path)
    Returns the rows of the file as a list of dicts, one per user.
    The first one for data/users.csv is:
    {"username": "admin", "name": "Ana Admin", "role": "admin", "active": "yes"}

active_usernames(path, role)
    Returns the usernames of the users in the file who have that role
    and are active, in the order they appear.
    active_usernames(DATA_FOLDER / "users.csv", "tester")  ->  ["tester", "maria"]

write_users(users, path)
    Writes a list of user dicts to a CSV file with the same four columns,
    in the same order, with a header line. Returns nothing.
"""

import csv
from pathlib import Path

DATA_FOLDER = Path(__file__).parent / "data"


def read_users(path):
    with open(path, newline="") as file:
        rows = list(csv.DictReader(file))

    return rows


def active_usernames(path, role):
    with open(path, newline="") as file:
        users = []
        rows = list(csv.DictReader(file))
        for row in rows:
            if row["role"] == role and row["active"] == "yes":
                users.append(row["username"])
    return users


def write_users(users, path):

    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["username", "name", "role", "active"])
        writer.writeheader()
        writer.writerows(users)


# When your functions exist, remove the "# " from the start of the lines below and run
# this file. They run only when you run the file, not when the checks import it.
if __name__ == "__main__":
    users = read_users(DATA_FOLDER / "users.csv")
    list_users = [
        {"username": "maria", "name": "Maria João", "role": "admin", "active": "yes"},
        {"username": "joao", "name": "João Afonso", "role": "tester", "active": "no"},
    ]
    print(*users, sep="\n")
    print(active_usernames(DATA_FOLDER / "users.csv", "tester"))
    print(write_users(list_users, DATA_FOLDER / "users_test.csv"))
