
class Restaurant:
    def __init__(self):
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []

    def add_item_to_menu(self):
        item = input("Enter food item: ")
        price = float(input("Enter item price: "))

        self.menu_items[item] = price

        print(f"{item} has been added to the menu successfully!")

    def book_tables(self):
        customer = input("Enter customer name: ")
        table_number = int(input("Enter table number: "))

        reservation = {
            "customer": customer,
            "table_number": table_number
        }

        self.book_table.append(reservation)

        print(f"Table {table_number} has been booked for {customer}.")

    def customer_order(self):
        customer = input("Enter customer name: ")
        order = input("Enter food item ordered: ")

        if order in self.menu_items:
            customer_order = {
                "customer": customer,
                "order": order
            }

            self.customer_orders.append(customer_order)
            print(f"{customer} ordered {order}.")
        else:
            print(f"Sorry, {order} is not available on the menu.")

    def print_menu(self):
        print("\n------ RESTAURANT MENU ------")

        for item, price in self.menu_items.items():
            print(f"{item}: Ksh {price}")

    def print_reservations(self):
        print("TABLE RESERVATIONS")

        for reservation in self.book_table:
            print(
                f"Customer: {reservation['customer']}, "
                f"Table: {reservation['table_number']}"
            )

    def print_orders(self):
        print("CUSTOMER ORDERS")

        for order in self.customer_orders:
            print(
                f"Customer: {order['customer']}, "
                f"Order: {order['order']}"
            )


restaurant = Restaurant()

restaurant.add_item_to_menu()
restaurant.add_item_to_menu()

restaurant.book_tables()
restaurant.book_tables()

restaurant.customer_order()
restaurant.customer_order()

restaurant.print_menu()
restaurant.print_reservations()
restaurant.print_orders()
