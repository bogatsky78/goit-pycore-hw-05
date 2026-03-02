from colorama import Fore, Style

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def main():
    print_done("Welcome to the assistant bot!")
    contacts = {}
    while True:
        command = input(Fore.BLUE + "Enter a command: " + Fore.RESET).strip().lower()
        command, *args = parse_input(command)

        match command:
            case "close" | "exit":
                print_done("Good bye!")
                break
            case "hello":
                print_done("How can I help you?")
            case "add":
                add_contact(args, contacts)
            case "phone":
                show_phone(args, contacts)
            case "change":
                change_contact(args, contacts)
            case "delete":
                delete_contact(args, contacts)
            case "all":
                show_all_contacts(contacts)
            case _:
                print_error("Invalid command.")

def print_done(message: str):
    print(Fore.GREEN + message + Style.RESET_ALL)

def print_error(message: str):
    print(Fore.RED + message + Style.RESET_ALL)
    pass

def input_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (IndexError, TypeError, ValueError, KeyError) as e:
            print_error(f"{e}")
        except Exception as e:
            print_error(f"Unknownrror occurred")
    return wrapper

@input_error
def show_all_contacts(contacts):
    if not contacts:
        raise ValueError("No contacts found.")
    else:
        for name, phone in contacts.items():
            print_done(f"{name}: {phone}")

@input_error
def show_phone(args, contacts) -> bool:
    if len(args) < 1:
        raise ValueError("You have to provide name to show a contact.")
    name = args[0]
    if name in contacts:
        print_done(f"{name}: {contacts[name]}")
        return True
    else:
        raise ValueError("No contacts found.")

@input_error
def add_contact(args, contacts) -> bool:
    if len(args) < 1:
        raise ValueError("You have to provide both name and phone number to add a contact.")

    if len(args) < 2:
        raise ValueError("You have to provide phone number to add a contact.")
    
    if args[0] in contacts:
        raise ValueError("Contact already exists. Use 'change' command to update the phone number.")
    
    if not args[1].isdigit():
        raise ValueError("Phone number must contain only digits.")
    
    name, phone = args
    contacts[name] = phone
    print_done("Contact added.")
    return True

@input_error
def delete_contact(args, contacts) -> bool:
    if len(args) < 1:
        raise ValueError("You have to provide name to delete a contact.")
    name = args[0]
    if name in contacts:
        del contacts[name]
        print_done("Contact deleted.")
        return True
    else:
        raise ValueError("Contact not found")

@input_error
def change_contact(args, contacts) -> bool:
    if len(args) < 1:
        raise ValueError("You have to provide both name and phone number to change a contact.")

    if len(args) < 2:
        raise ValueError("You have to provide phone number to change a contact.")
    
    if args[0] not in contacts:
        raise ValueError("Contact not found")
    
    if not args[1].isdigit():
        raise ValueError("Phone number must contain only digits.")

    name, phone = args
    contacts[name] = phone
    print_done("Contact updated.")
    return True

if __name__ == "__main__":
    main()