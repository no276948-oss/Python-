import customer
import admin
import order
import menu
from colorama import Fore, Style
import time


def main():
    ADMIN_PASSWORD = "serbzo"

    while True:
        print(Fore.CYAN + "===== Simple Cafe =====" + Style.RESET_ALL)
        print(Fore.GREEN + "1. Admin" + Style.RESET_ALL)
        print("2. Customer")
        print(Fore.RED + "3. Exit" + Style.RESET_ALL)

        choice = input("Select option (1-3): ").strip()

        if choice == "1":
            password_attempt = input("Enter admin password: ").strip()
            if password_attempt == ADMIN_PASSWORD:
                print(Fore.GREEN + "Access granted!" + Style.RESET_ALL)
                
                for i in range(4):
                    dot="."*i
                    print(f"loading{dot}", end="\r", flush=True)
                    time.sleep(0.5)
                admin.main()
            else:
                print(Fore.RED + "Incorrect password!" + Style.RESET_ALL)

        elif choice == "2":
            customer.main()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print(Fore.RED + "Invalid choice! Please enter 1, 2, or 3." + Style.RESET_ALL)


if __name__ == "__main__":
    main()