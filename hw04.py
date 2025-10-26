import re

PHONE_RE = re.compile(r"^\+?\d{7,15}$")

def normalize_phone(phone: str) -> str:
    # Видаляємо пробіли, дужки та дефіси для уніфікації формату
    cleaned = re.sub(r"[()\s\-]", "", phone)
    return cleaned

def is_valid_phone(phone: str) -> bool:
    # Перевіряємо, що номер складається з 7–15 цифр і може починатися з '+'
    return bool(PHONE_RE.fullmatch(phone))

def is_valid_args_count(args, expexted_count):
    return len(args) == expexted_count

def is_contact_exist(name, contacts):
    return name in contacts

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    if not is_valid_args_count(args, 2):
        return "Incorrect format."
    
    name, phone = args
    phone = normalize_phone(phone)

    if not is_valid_phone(phone):
        return "Invalid phone format. Use digits with optional leading '+', 7–15 digits."
    
    contacts[name] = phone
    return "Contact added."


def change(args, contacts):
    if not is_valid_args_count(args, 2):
        return "Incorrect format."
    
    name, phone = args
    if not is_contact_exist(name, contacts):
        return f"There is no contact with the name {name}."
    
    phone = normalize_phone(phone)
    if not is_valid_phone(phone):
        return "Invalid phone format. Use digits with optional leading '+', 7–15 digits."
    
    contacts[name] = phone
    return "Contact changed."


def show_phone(args, contacts):
    if not is_valid_args_count(args, 1):
        return "Incorrect format."

    name = args[0]
    if name in contacts:
        return contacts[name]   
    return f"There is no contact with the name {name}."

def show_all(contacts):
    if not contacts:
        return f"There are no contacts to show."
    
    result = ""

    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result.strip()

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
