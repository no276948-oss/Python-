import menu
import order
from colorama import Fore, Style

def order_submenu():
    print(Fore.BLUE + "=== Order Options ===")
    print(Fore.CYAN + "1: Place new order")
    print(Fore.YELLOW + "2: Update order quantity")
    print(Fore.RED + "3: Delete order item" + Style.RESET_ALL)
    print(Fore.GREEN+"4: Calculate bill"+Style.RESET_ALL)
    print(Fore.WHITE+"5: Show current menu"+Style.RESET_ALL)
    print("6: Show current orders")
    print("7: Exit")
    choice = input("Choose (1-7): ")
    return choice

def main():
    current_menu = menu.menu_item

    while True:
        choice = order_submenu()
        if choice == "1":
            menu.display_menu(current_menu)
            item = input("Enter item name: ").strip()
            try:
                qty = int(input("Enter quantity: "))
                if qty <= 0:
                    print("Quantity must be positive!")
                    continue
                order.add_order(item, qty)
            except ValueError:
                print("Please enter a valid number for quantity!")
        elif choice == "2":
            order.show_orders()
            item = input("Which dish to update? ").strip()
            try:
                new_qty = int(input("New quantity: "))
                if new_qty <= 0:
                    print("Quantity must be positive!")
                    continue
                order.update_quantity(item, new_qty)
            except ValueError:
                print("Please enter a valid number for quantity!")
        elif choice == "3":
            order.show_orders()
            item = input("Which dish to remove? ").strip()
            order.delete_order(item)
        elif choice == "4":
            order.bill()
        elif choice == "5":
            menu.display_menu(current_menu)
        elif choice == "6":
            order.show_orders()
        elif choice == "7":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice! (1-7 only)")

if __name__ == "__main__":
    main()