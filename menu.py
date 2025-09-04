menu_item = {
    'shero': 50,
    'doro': 150,
    'ketfo': 200,
    'injera': 25
}

def display_menu(menu):  
    print("~===Current Menu===~")
    for item, price in menu.items():
        print(f"{item}: {price} birr")
    print()

def add(menu):  # ADD 
    while True:
        try:
            name = input("name of the food: ")
            if name == 'done':
                break

            price = float(input("Price of the food: "))
            menu[name] = price
            print(f"{name} added to menu")
            print("would you like to add another? Y/n")
            o = input("y/n::").lower()
            if o == 'y':
                print(name)
            elif o == 'n':
                break
        except ValueError:
            print('Invalid number')
    return menu

def delete(menu):  # DELETE dishes
    while True:
        food = input("Enter the dish you want to delete or 'done': ")
        if food.lower() == 'done':
            break
        if food in menu:
            del menu[food]
            print(f"{food} deleted")
            print("♤" * 15)
        else:
            print(f"{food} not found")

        cont = input("Would you like to delete another? Y/n: ").lower()
        if cont == 'n':
            break
    return menu

def update_price(menu):  # update prices
    while True:
        try:
            name = input("Enter the name of the food, or 'done': ")
            if name.lower() == 'done':
                break
            if name in menu:
                update = float(input("New price: "))
                menu[name] = update
                print(f"{name} updated")
                print("♤" * 5)

                cont = input("Would you like to update another? Y/n: ").lower()
                if cont == 'n':
                    break
            else:
                print(f"{name} not found")
        except ValueError:
            print('Invalid price')
    return menu

def search(menu):  # searches for dishes
    while True:
        name = input("What do you want to search? (or type 'done' to exit) ")
        if name.lower() == 'done':
            break
        if name in menu:
            print(f"{name}: {menu[name]}")
            print("▪︎" * 7)
        else:
            print('Not found')

        cont = input("Would you like to search for another? Y/n: ").lower()
        if cont == 'n':
            break