import time
from tkinter import messagebox
from group_3_customer import Customer
from group_3_database import Database


# This class contains all the methods and attributes used to process order information
class Order():
    # These are constants used in the ordering process
    PRODUCTS = {}
    DELIVERY_FEE = 3
    DISCOUNT = 0.1
    DISCOUNT_THRESHOLD = 35
    TAX = 0.23

    # This method initialises the attributes for each instance of the class
    def __init__(self, products):
        self.pizzas = []
        self.drinks = []
        self.id = "#" + str(int(time.time()))
        self.customer = Customer()
        self.delivery = False
        self.current_selection = {
            "name": "",
            "size": "",
            "price": 0,
            "toppings": []
        }
        Order.PRODUCTS = products

    # This method appends the current selection into the pizzas list. The selection may include a pizza and its toppings, or just toppings
    def add_selection(self):
        self.pizzas.append(self.current_selection.copy())
        self.current_selection = {"name": "", "size": "","price": 0,"toppings": []}

    # This method adds a drink into the list of drinks
    def add_drink(self, drink):
        self.drinks.append(drink)

    # This method clears the current order
    def clear(self):
      self.drinks = []
      self.pizzas = []
      self.current_selection = {"name": "", "size": "","price": 0,"toppings": []}

    # This method counts all the items inside the order by adding the amount of drinks, pizzas and toppings and returns the sum
    def get_total_items(self):
        count = 0
        count += len(self.drinks)
        for pizza in self.pizzas:
            if pizza["name"] != "":
                count += 1
            count += len(pizza["toppings"])
        return count

    # This method goes through all the items in the order and sums the prices of each of them, including the delivery fee if it is a delivery order. Total sum is returned at the end
    def get_total_price(self):
        total = 0
        for pizza in self.pizzas:
            total += pizza['price']
            for topping in pizza['toppings']:
                total += topping[1]
        for drink in self.drinks:
            total += drink[1]
        if self.delivery:
            total += Order.DELIVERY_FEE
        return total
      
    # This method generates the breakdown string that is shown on the right side of the panel. It goes through all the items in the order and formats them with their price and the total amount at the bottom. If the number of items is bigger than the "max_items" argument, the items are truncated so it doesn't show too many of them and just shows the amount
    def generate_breakdown(self, max_items):
        breakdown = ""
        total = 0

        for pizza in self.pizzas:
            if pizza["name"] != "":
                breakdown += f"{pizza['name']}  {pizza['price']}€\n"
                total += pizza['price']
                for topping in pizza["toppings"]:
                    breakdown += f"    - {topping[0]}  {topping[1]}€\n"
                    total += topping[1]
            else:
                for topping in pizza["toppings"]:
                    breakdown += f"{topping[0]}  {topping[1]}€\n"
                    total += topping[1]

        for drink in self.drinks:
            breakdown += f"{drink[0]}  {drink[1]}€\n"
            total += drink[1]

        if self.delivery:
            breakdown += f"\nDelivery fee {Order.DELIVERY_FEE}€"

        if breakdown.count("\n") > max_items:
            breakdown = "\n".join(
                breakdown.split("\n")[:max_items]
            ) + f"\n...... {self.get_total_items() - max_items} more"

        breakdown += f"\nTotal: {total + Order.DELIVERY_FEE if self.delivery else 0}€"
        return breakdown

    # This method reads the orders database, inserts the new order into it and then saves it again, all of it using the static methods from the Database class
    def complete_order(self):
        orders = Database.read_json_database("group_3_orders.json")
        order_data = {
            "id": self.id,
            "total_price": self.get_total_price(), # Doesn't include the discount
            "discount": round((self.get_total_price() - Order.DELIVERY_FEE) * Order.DISCOUNT if (self.get_total_price() - Order.DELIVERY_FEE) > Order.DISCOUNT_THRESHOLD else 0, 2),
            "food": [pizza for pizza in self.pizzas],
            "drinks": [drink for drink in self.drinks],
            "delivery": self.delivery,
            "customer_id": self.customer.generate_customer_id()
        }
        orders[self.id] = order_data
        Database.save_json_database("group_3_orders.json", order_data)

# This method saves the receipt using a static method from the database class and then displays a confirmation message.

    def save_receipt(self):
        Database.save_plain_text(f"receipts/receipt_{self.id}.txt",
                                 self.generate_receipt())
        messagebox.showinfo(
            "Successfuly saved the receipt",
            f"The receipt {self.id} for {self.customer.first_name} has been saved"
        )

# This method rounds the number passed and converts it into a string with two decimals even if it's two zeros.

    def add_decimals(self, number):
        return f"{round(number, 2):.2f}"


# This method generates the receipt, applies the discount if needed, calculates the tax amount and then generates a string containing all the customer information and order details in the format of a receipt.

    def generate_receipt(self):
        total_price = self.get_total_price()
        total_discount = 0

        if total_price >= Order.DISCOUNT_THRESHOLD:
            total_discount = (total_price - Order.DELIVERY_FEE) * Order.DISCOUNT

        tax_amount = (total_price - total_discount) * Order.TAX

        receipt = ("\n---------------RECEIPT---------------\n" +
                   "           Six Starr Pizza\n" +
                   "-------------------------------------\n" +
                   f"Receipt Number: {self.id:>21}\n" +
                   "-------------------------------------\n" +
                   f"First Name: {self.customer.first_name:>25}\n" +
                   f"Last Name: {self.customer.last_name:>26}\n" +
                   f"Phone Number: {self.customer.phone:>23}\n" +
                   "-------------------------------------\n")

        for pizza in self.pizzas:
            if pizza[
                    'name'] != "":  # If pizza name is empty it means only toppings were ordered
                receipt = receipt + f"{pizza['name']:<22}{'€' + self.add_decimals(pizza['price']):>15}\n"
                for topping in pizza['toppings']:
                    receipt = receipt + f"  - {topping[0]:<22}{'€' + self.add_decimals(topping[1]):>11}\n"
            else:
                for topping in pizza['toppings']:
                    receipt = receipt + f"{topping[0]:<22}{'€' + self.add_decimals(topping[1]):>15}\n"

        for drink in self.drinks:
            receipt = receipt + f"{drink[0]:<22}{'€' + self.add_decimals(drink[1]):>15}\n"

        receipt = receipt + (
            "-------------------------------------\n" +
            f"Discount:{'-€' + self.add_decimals(total_discount):>28}\n" +
            f"Subtotal:{'€' + self.add_decimals(total_price - total_discount - tax_amount):>28}\n"
            + f"VAT (23%):{'€' + self.add_decimals(tax_amount):>27}\n" +
            "Delivery fee:{:>24}\n".format('€' + self.add_decimals(
                Order.DELIVERY_FEE) if self.delivery else "€0.00") +
            "-------------------------------------\n" +
            f"Total:{'€' + self.add_decimals(total_price - total_discount):>31}\n"
            + "-------------------------------------\n")
        return receipt
