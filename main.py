import os
import json

CONTACTS_FILE = "contacts.txt"

# ─── File Handling ───────────────────────────────────────────────

def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return {}
    with open(CONTACTS_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=4, ensure_ascii=False)

# ─── Core Functions ──────────────────────────────────────────────

def add_contact(contacts):
    print("\n── Add New Contact ──")
    name = input("  Name    : ").strip()
    if not name:
        print("  Name cannot be empty.")
        return
    if name.lower() in [k.lower() for k in contacts]:
        print(f"  Contact '{name}' already exists.")
        return
    phone = input("  Phone   : ").strip()
    email = input("  Email   : ").strip()
    address = input("  Address : ").strip()
    contacts[name] = {"phone": phone, "email": email, "address": address}
    save_contacts(contacts)
    print(f"  ✓ Contact '{name}' added successfully.")

def view_contacts(contacts):
    print("\n── All Contacts ──")
    if not contacts:
        print("  No contacts found.")
        return
    for i, (name, info) in enumerate(sorted(contacts.items()), 1):
        print(f"\n  [{i}] {name}")
        print(f"       Phone   : {info.get('phone', '-')}")
        print(f"       Email   : {info.get('email', '-')}")
        print(f"       Address : {info.get('address', '-')}")

def search_contact(contacts):
    print("\n── Search Contact ──")
    query = input("  Enter name to search: ").strip().lower()
    results = {k: v for k, v in contacts.items() if query in k.lower()}
    if not results:
        print("  No contacts found.")
        return
    for name, info in results.items():
        print(f"\n  Name    : {name}")
        print(f"  Phone   : {info.get('phone', '-')}")
        print(f"  Email   : {info.get('email', '-')}")
        print(f"  Address : {info.get('address', '-')}")

def edit_contact(contacts):
    print("\n── Edit Contact ──")
    name = input("  Enter name to edit: ").strip()
    match = next((k for k in contacts if k.lower() == name.lower()), None)
    if not match:
        print(f"  Contact '{name}' not found.")
        return
    print(f"  Editing '{match}' — press Enter to keep current value.")
    info = contacts[match]
    phone = input(f"  Phone   [{info.get('phone', '')}]: ").strip()
    email = input(f"  Email   [{info.get('email', '')}]: ").strip()
    address = input(f"  Address [{info.get('address', '')}]: ").strip()
    if phone:   info["phone"]   = phone
    if email:   info["email"]   = email
    if address: info["address"] = address
    save_contacts(contacts)
    print(f"  ✓ Contact '{match}' updated successfully.")

def delete_contact(contacts):
    print("\n── Delete Contact ──")
    name = input("  Enter name to delete: ").strip()
    match = next((k for k in contacts if k.lower() == name.lower()), None)
    if not match:
        print(f"  Contact '{name}' not found.")
        return
    confirm = input(f"  Are you sure you want to delete '{match}'? (y/n): ").strip().lower()
    if confirm == "y":
        del contacts[match]
        save_contacts(contacts)
        print(f"  ✓ Contact '{match}' deleted.")
    else:
        print("  Cancelled.")

# ─── Main ────────────────────────────────────────────────────────

def main():
    contacts = load_contacts()

    menu = {
        "1": ("Add new contact",        add_contact),
        "2": ("View all contacts",       view_contacts),
        "3": ("Search contact by name",  search_contact),
        "4": ("Edit contact",            edit_contact),
        "5": ("Delete contact",          delete_contact),
        "6": ("Exit",                    None),
    }

    while True:
        print("\n" + "=" * 40)
        print("         📒 Contact Book")
        print("=" * 40)
        for k, (label, _) in menu.items():
            print(f"  {k}. {label}")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        elif choice in menu:
            _, func = menu[choice]
            func(contacts)
        else:
            print("  Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
