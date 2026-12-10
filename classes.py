#PART1
#use dictionaries and lists to store the data
class Restaurant:
    def __init__(self, menu_items, book_table, customer_orders):
        self.menu_items = menu_items
        self.book_table = book_table
        self.customer_orders = customer_orders

    def add_item_to_menu(self, item_name, item_price):
        '''Adding Items to the menu''' 
        self.menu_items[item_name] = item_price

    def book_tables(self, table_number, customer_name):
        '''Making table reservations'''
        self.book_table[table_number] = customer_name

    def customer_order(self, customer_name, item):
        '''Take customers orders'''
        order = {"customer": customer_name, "item": item}
        self.customer_orders.append(order)

my_restaurant = Restaurant({}, {}, [])
my_restaurant.add_item_to_menu("Burger", 12.0)  
my_restaurant.add_item_to_menu("Pizza", 15.0)

my_restaurant.book_tables(1, "John")
my_restaurant.book_tables(2, "Yuri")

my_restaurant.customer_order("John", "Burger")
my_restaurant.customer_order("Yuri", "Pizza")

print("---- Menu ----")
for item_name, item_price in my_restaurant.menu_items.items():
    print(f"{item_name}: ${item_price}")


print("---- Table Reservations ----")
for table_number, customer_name in my_restaurant.book_table.items():
    print(f"{table_number}: {customer_name}")


print("---- Customer Orders ----")
for order in my_restaurant.customer_orders:
    print(f"{order['customer']}, {order['item']}")

#part 2
class Inventory:
    def __init__(self):
        self.item_details = {}
         

    def add_item(self, item_id, item_name, stock_count, price):
        '''Adding items to the inventory'''
        details = {"item_name": item_name, "stock_count": stock_count, "price": price}
        self.item_details[item_id] = details

    def update_item(self, item_id, stock_count, price):
        '''Updating items'''
        if item_id in self.item_details:
            self.item_details[item_id]["stock_count"] = stock_count
            self.item_details[item_id]["price"] = price
            print(f"Item {item_id} updated.")

        else:
            print(f"Item {item_id} not found!")    

    def check_item_details(self, item_id):
        '''Item Details'''

        if item_id in self.item_details:
            details = self.item_details[item_id]

            print(f"ID {item_id}: {details['item_name']}, Stock: {details['stock_count']}, Price: {details['price']}")

        else:
            print(f"Item {item_id} not found!")

 
my_inventory = Inventory()  
my_inventory.add_item(10, "Laptop", 50, 1000) 
my_inventory.add_item(11, "Mouse", 78, 500)

print("---- Details ----")
for item_id, details in my_inventory.item_details.items():
    print(f"ID {item_id}: {details['item_name']}, Stock: {details['stock_count']}, Price: {details['price']}")


print("---- Update item ----")
my_inventory.update_item(10, 40, 950)


print("---- Check Item ----")
my_inventory.check_item_details(10)

