import menu

current_orders = []

def add_order(item_name, quantity=1):
    while True:
        if item_name in menu.menu_item:
            current_orders.append({
                "item": item_name,
                "quantity": quantity,
                "price": menu.menu_item[item_name]
            })
            print(f"{quantity}x {item_name} added to order!")
            print("<>" * 15)
            return True
        else:
            print(f"{item_name} not found in menu!")
            print("<>" * 15)
            return False

def update_quantity(item_name, new_quantity):
    while True:
        for order in current_orders:
            if order["item"] == item_name:
                order["quantity"] = new_quantity
                print(f"{item_name} quantity updated to {new_quantity}!")
                print("<>" * 15)
                return True

        if not current_orders:
            print("No orders to update!")
            print("<>" * 15)
            break

        print(f"{item_name} not found in current orders!")
        print("<>" * 15)
        break

    return False

def delete_order(item_name):
    while True:
        for order in current_orders:
            if order["item"] == item_name:
                current_orders.remove(order)
                print(f"{item_name} removed from orders!")
                print("<>" * 15)
                return True

        if not current_orders:
            print("No orders to delete!")
            print("<>" * 15)
            break

        print(f"{item_name} not found in current orders!")
        print("<>" * 15)
        break

    return False

def bill():
    print("<>" * 15)
    total = sum(order["price"] * order["quantity"] for order in current_orders)
    print(f"Total bill: {total} birr")
    print("VAT: 15%")
    vat = total * 0.15
    print(f"VAT amount: {vat} birr")
    vtotal = total + vat
    print(f"Total with VAT: {vtotal} birr")
    print("<>" * 15)
    return vtotal

def show_orders():
    if not current_orders:
        print("No current orders!")
        print("<>" * 15)
        return

    print("Current Orders:")
    for i, order in enumerate(current_orders, 1):
        print(f"{i}. {order['item']} - {order['quantity']}x {order['price']} birr each")
    print("<>" * 15)