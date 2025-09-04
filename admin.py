import menu
from colorama import Fore, Style

def display_admin_options():
    print("《》》《" * 5)
    print("========#ADMIN MENU - SIMPLE CAFE#========")
    print("》《《》" * 5)
    print("\n")
    print(Fore.GREEN + "1: Add dish to menu")
    print(Fore.RED + "2: Delete dish from menu" + Style.RESET_ALL)
    print(Fore.YELLOW + "3: Update dish price")
    print("4: Search dish")
    print("5: Show current menu")
    print("6: Exit")

def main():
    current_menu = menu.menu_item

    while True:
        display_admin_options()
        try:
            choice = int(input(Fore.WHITE + "Enter your choice (1-6): " + Style.RESET_ALL))

            if choice == 1:
                menu.display_menu(current_menu)
                menu.add(current_menu)
            elif choice == 2:
                menu.delete(current_menu)
            elif choice == 3:
                menu.display_menu(current_menu)
                menu.update_price(current_menu)
            elif choice == 4:
                menu.search(current_menu)
            elif choice == 5:
                menu.display_menu(current_menu)
            elif choice == 6:
                print("Exiting admin menu...")
                break
            else:
                print("Please enter 1-6 only!")
        except ValueError:
            print("Please enter numbers only!")

if __name__ == "__main__":
    main()