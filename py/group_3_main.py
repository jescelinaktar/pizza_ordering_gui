from group_3_order import Order
from group_3_display import Display
from group_3_database import Database

# We run the function that checks all databases
if not Database.check_databases():
  exit()

products = Database.read_json_database("group_3_products.json")

order1 = Order(products)
root = Display.initialize_window(order1, "Six Starr Pizza 🍕")

Display.root = root

Display.registration_form()

root.mainloop()
