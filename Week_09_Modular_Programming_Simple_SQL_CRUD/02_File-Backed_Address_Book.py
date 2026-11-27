"""
TASK: 02 File-Backed Address Book

# Storing contacts in a JSON file.
Supports:
- Add
- Delete
- Update
- Show all
Upload the JSON file to Git

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import json
from pathlib import Path

DATA_FILE = Path("contacts.json")

def load_contacts():
    with DATA_FILE.open("r") as f:
        return json.load(f)

def save_contacts(contacts: list[dict]):
    with DATA_FILE.open("w") as f:
        json.dump(contacts, f, indent=2)

def add_contact(contacts: list[dict], name: str, phone: str, email: str):
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)

def update_contact(contacts: list[dict], index: int, name: str, phone: str, email: str):
    if 0 <= index < len(contacts):
        contacts[index] = {"name": name, "phone": phone, "email": email}
        save_contacts(contacts)
        return True
    return False

def show_all_contacts(contacts: list[dict]):
    for i, contact in enumerate(contacts):
        print(f"{i}: {contact['name']} - {contact['phone']} - {contact['email']}")

def delete_contact(contacts: list[dict], name: str):
    for i, contact in enumerate(contacts):
        if contact["name"] == name:
            contacts.pop(i)
            save_contacts(contacts)
            return True
    return False