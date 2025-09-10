import tkinter as tk
from tkinter import messagebox
from tabulate import tabulate
from group_3_order import Order


class Display():
  NAME = ""
  root = None
  title = None
  order = None
  breakdown_label = None
  toppings_selected_label = None

  #the initialize_window function creates the main window of the app, giving it a name and connecting it to an order
  @staticmethod
  def initialize_window(order, shop_name):
    root = tk.Tk()
    root.option_add("*Font", ("Roboto", 10))
    Display.NAME = shop_name
    root.title(Display.NAME)
    Display.order = order
    return root

#the delivery_form function decides whether to show or hide the delivery form based on whether the user decides to have pizzas delivered or not

  @staticmethod
  def delivery_form(show, frame):
    if show:
      frame.grid()
    else:
      frame.grid_remove()
    Display.order.delivery = show

#the registration_form function builds a form where customers can enter their detail like name, address, email etc.

  @staticmethod
  def registration_form():
    title_label = tk.Label(Display.root,
                           text=Display.NAME,
                           font=("Roboto", 16))
    title_label.grid(row=0, column=0, columnspan=2, pady=8)
    Display.title = title_label

    customer_reg_frame = tk.Frame(Display.root)
    customer_reg_frame.grid(row=2, column=0, pady=8, padx=10)

    registration_title = tk.Label(customer_reg_frame,
                                  text="Customer information",
                                  font=("Roboto", 14))
    registration_title.grid(row=0, column=0, columnspan=2, pady=(0, 25))

    address_frame = tk.Frame(customer_reg_frame)
    address_frame.grid(row=6, column=0, columnspan=2, sticky='w')
    address_frame.grid_remove()

    first_name_label = tk.Label(customer_reg_frame, text="First name:")
    first_name_entry = tk.Entry(customer_reg_frame)
    last_name_label = tk.Label(customer_reg_frame, text="Last name:")
    last_name_entry = tk.Entry(customer_reg_frame)
    email_label = tk.Label(customer_reg_frame, text="Email:")
    email_entry = tk.Entry(customer_reg_frame)
    phone_number_label = tk.Label(customer_reg_frame, text="Phone Number:")
    phone_number_entry = tk.Entry(customer_reg_frame)

    first_name_label.grid(row=1, column=0, sticky='w')
    first_name_entry.grid(row=1, column=1)

    last_name_label.grid(row=2, column=0, sticky='w')
    last_name_entry.grid(row=2, column=1)

    email_label.grid(row=3, column=0, sticky='w')
    email_entry.grid(row=3, column=1)

    phone_number_label.grid(row=4, column=0, sticky='w')
    phone_number_entry.grid(row=4, column=1)

    # We use ljust function to add some padding (if needed) on the address form to math the one above
    address_label = tk.Label(address_frame, text="Address:".ljust(18))
    address_entry = tk.Entry(address_frame)

    town_label = tk.Label(address_frame, text="Town:".ljust(18))
    town_entry = tk.Entry(address_frame)

    county_label = tk.Label(address_frame, text="County:".ljust(18))
    county_entry = tk.Entry(address_frame)

    eircode_label = tk.Label(address_frame, text="Eircode:".ljust(18))
    eircode_entry = tk.Entry(address_frame)

    address_label.grid(row=6, column=0, sticky='w')
    address_entry.grid(row=6, column=1)

    town_label.grid(row=7, column=0, sticky='w')
    town_entry.grid(row=7, column=1)

    county_label.grid(row=8, column=0, sticky='w')
    county_entry.grid(row=8, column=1)

    eircode_label.grid(row=9, column=0, sticky='w')
    eircode_entry.grid(row=9, column=1)

    # Checkbox for delivery option
    delivery_var = tk.BooleanVar()
    delivery_checkbox = tk.Checkbutton(customer_reg_frame,
                                       text="Delivery",
                                       variable=delivery_var,
                                       command=lambda: Display.delivery_form(
                                           delivery_var.get(), address_frame))
    delivery_checkbox.grid(row=5, columnspan=2)

    submit_button = tk.Button(
        customer_reg_frame,
        text="Set customer details",
        command=lambda: Display.order.customer.register_customer_details(
            {
                "first_name": first_name_entry.get(),
                "last_name": last_name_entry.get(),
                "email": email_entry.get(),
                "phone": phone_number_entry.get(),
                "address": address_entry.get(),
                "town": town_entry.get(),
                "county": county_entry.get(),
                "eircode": eircode_entry.get(),
                "delivery": delivery_var.get()
            }, customer_reg_frame, Display.menu))
    submit_button.grid(row=10, column=0, columnspan=2, pady=8)

#the generate_pizza_table function makes a list of pizzas and their prices in the different sizes

  @staticmethod
  def generate_pizza_table(pizzas):
    headers = ['Name', 'Small (€)', 'Medium (€)', 'Large (€)']
    table_data = []
    for pizza_name in pizzas:
      pizza_data = [pizza_name]
      for size in pizzas[pizza_name]["sizes"]:
        pizza_data.append(pizzas[pizza_name]["sizes"][size])
      table_data.append(pizza_data)

    return tabulate(table_data,
                    headers,
                    tablefmt="simple_outline",
                    stralign="center",
                    numalign="center")

#the generate_table function makes a list of toppings and drinks along with their prices

  @staticmethod
  def generate_table(elements):
    headers = ['Name', 'Price (€)']
    table_data = []
    for element in elements:
      table_data.append([element, elements[element]["price"]])
    return tabulate(table_data,
                    headers,
                    tablefmt="simple_outline",
                    stralign="center",
                    numalign="center")

#the update_pizza function updates the selected pizza with its name and size

  @staticmethod
  def update_pizza(selected_pizza, size):
    Display.order.current_selection["name"] = selected_pizza["name"]
    Display.order.current_selection["size"] = size
    Display.order.current_selection["price"] = Order.PRODUCTS["pizzas"][
        selected_pizza["name"]]["sizes"][size]

#the update_toppings function adds the toppings to the selected pizza

  @staticmethod
  def update_toppings(topping_name):
    Display.order.current_selection["toppings"].append(
        (topping_name, Order.PRODUCTS["toppings"][topping_name]["price"]))
    Display.update_breakdown()

#the destroy_frame function clears out everything on that area of the screen

  @staticmethod
  def destroy_frame(frame):
    for widget in frame.winfo_children():
      widget.destroy()

#the size_selection function shows the sizes for the pizza and updates the selection you have chosen

  @staticmethod
  def size_selection(selected_pizza, sizes_frame):
    # We delete all the widgets if the frame is not empty (so it doesn't create overlapping widgets when we select a different pizza)
    if len(sizes_frame.winfo_children()) > 0:
      for widget in sizes_frame.winfo_children():
        widget.destroy()

    available_sizes = [
        pizza_size.capitalize() for pizza_size in selected_pizza["sizes"]
    ]
    selected_size = tk.StringVar()
    selection_menu = tk.OptionMenu(
        sizes_frame,
        selected_size,
        *available_sizes,
        command=lambda selected: Display.update_pizza(selected_pizza,
                                                      selected.lower()))
    selection_menu.grid(row=6, column=0)

    sizes_frame.grid(row=6, column=0, columnspan=1)

#the add_pizza_cleanup function adds the pizza to the order and resets it so you can choose another pizza

  @staticmethod
  def add_pizza_cleanup(sizes_frame, selected_pizza):
    selected_pizza.set("")
    if len(Display.order.current_selection["toppings"]) > 0 or Display.order.current_selection["name"] != "":
      Display.destroy_frame(sizes_frame)
      # We pass a copy because otherwise we pass it as reference and will be modified when we add another pizza
      Display.order.add_selection()
    else:
      messagebox.showerror("Error",
                           "Please add at least one item to the pizza order")
    Display.update_breakdown()

#the clear_order function clears out the current order removing all selected items and updating the display
  @staticmethod
  def clear_order(sizes_frame):
    Display.order.clear()
    Display.destroy_frame(sizes_frame)
    Display.update_breakdown()

#the update_breakdown function updates the display to show the current order details like the toppings and prices

  @staticmethod
  def update_breakdown():
    Display.toppings_selected_label.config(
        text=
        f"Toppings selected: {len(Display.order.current_selection['toppings'])}"
    )
    Display.breakdown_label.config(text=Display.order.generate_breakdown(
        max_items=20))

#the add_drink function adds a drink to the order and updates the display

  @staticmethod
  def add_drink(drink):
    Display.order.add_drink(drink)
    Display.update_breakdown()

#the receipt function shows a window with the receipt from the current order and allows you to save it

  @staticmethod
  def receipt():
    if Display.order.get_total_items() > 0:
      receipt_window = tk.Toplevel(Display.root)
      receipt_window.title(f"Receipt {Display.order.id}")
      label = tk.Label(
          receipt_window,
          text=Display.order.generate_receipt(),
          justify="left",
          font=("Courier", 10)
      )  # We need to change font to a monospace one so the format doesn't break
      label.pack()

      save_btn = tk.Button(receipt_window,
                           text="Save receipt",
                           command=lambda: Display.order.save_receipt(),
                           width=15,
                           height=3)
      save_btn.pack(pady=8)
    else:
      messagebox.showerror("Error", "Please add at least 1 item")

#the complete_order function finished the order and asks for confirmation.  It then resets it so that you can make a new order

  @staticmethod
  def complete_order():
    if messagebox.askyesno("Confirm",
                           "Are you sure you want to complete the order?"):
      for widget in Display.root.winfo_children():
        widget.destroy()
      Display.root.geometry("")
      Display.registration_form()
      Display.order.complete_order()
      Display.order = Order(Display.order.PRODUCTS)


#the menu function sets up the main menu where you can choose pizza, toppings and drinks and can control the order

  @staticmethod
  def menu():
    Display.title.grid(row=0, column=0, columnspan=4, pady=8)
    order_title = tk.Label(
        Display.root,
        text=
        f"Order {Display.order.id} for {Display.order.customer.first_name}",
        font=("Roboto", 16))
    order_title.grid(row=1, column=0, columnspan=4, pady=(0, 50))

    pizza_title = tk.Label(Display.root, text="Pizzas", font=("Roboto", 14))
    pizza_title.grid(row=2, column=0, pady=(0, 10))

    pizza_table = tk.Label(
        Display.root,
        text=f"{Display.generate_pizza_table(Order.PRODUCTS['pizzas'])}",
        font=("Courier", 10))
    pizza_table.grid(row=3, column=0)

    toppings_title = tk.Label(Display.root,
                              text="Toppings",
                              font=("Roboto", 14))
    toppings_title.grid(row=2, column=1, pady=(0, 10))

    toppings_table = tk.Label(
        Display.root,
        text=f"{Display.generate_table(Order.PRODUCTS['toppings'])}",
        font=("Courier", 10))
    toppings_table.grid(row=3, column=1)

    drinks_title = tk.Label(Display.root, text="Drinks", font=("Roboto", 14))
    drinks_title.grid(row=2, column=2, pady=(0, 10))

    drinks_table = tk.Label(
        Display.root,
        text=f"{Display.generate_table(Order.PRODUCTS['drinks'])}",
        font=("Courier", 10))
    drinks_table.grid(row=3, column=2)

    pizza_select_label = tk.Label(Display.root, text="Select a pizza")
    pizza_select_label.grid(row=4, column=0)

    sizes_frame = tk.Frame(Display.root)

    available_pizzas = [pizza_name for pizza_name in Order.PRODUCTS["pizzas"]]
    selected_pizza = tk.StringVar()
    selection_menu = tk.OptionMenu(
        Display.root,
        selected_pizza,
        *available_pizzas,
        command=lambda selected: Display.size_selection(
            Order.PRODUCTS["pizzas"][selected], sizes_frame))
    selection_menu.grid(row=5, column=0)

    submit_button = tk.Button(
        Display.root,
        text="Add items to order",
        command=lambda: Display.add_pizza_cleanup(sizes_frame, selected_pizza),
        width=20,
        height=2)
    submit_button.grid(row=7, column=0)

    Display.toppings_selected_label = tk.Label(Display.root,
                                               text="Toppings selected: 0",
                                               justify="left")
    Display.toppings_selected_label.grid(row=4, column=1)

    for i, topping in enumerate(Order.PRODUCTS["toppings"], 0):
      topping_button = tk.Button(
          Display.root,
          text=f"Add {topping}",
          command=lambda topping=topping: Display.update_toppings(topping),
          width=20,
          height=2)
      topping_button.grid(row=5 + i, column=1, pady=5)

    select_drink_label = tk.Label(Display.root,
                                  text="Add a drink",
                                  justify="left")
    select_drink_label.grid(row=4, column=2)

    for i, drink in enumerate(Order.PRODUCTS["drinks"], 0):
      drink_button = tk.Button(
          Display.root,
          text=f"Add {drink}",
          command=lambda drink=drink: Display.add_drink(
              (drink, Order.PRODUCTS["drinks"][drink]["price"])),
          width=20,
          height=2)
      drink_button.grid(row=5 + i, column=2, pady=5)

    Display.breakdown_label = tk.Label(Display.root,
                                       text="",
                                       font=("Courier", 10),
                                       justify="left")
    Display.breakdown_label.grid(row=3, column=3, rowspan=40)

    complete_order_button = tk.Button(Display.root,
                                      text="Complete order",
                                      command=lambda: Display.complete_order(),
                                      width=20,
                                      height=2)
    complete_order_button.grid(row=0, column=3, pady=8)

    show_receipt_button = tk.Button(Display.root,
                                    text="Show receipt",
                                    command=lambda: Display.receipt(),
                                    width=20,
                                    height=2)
    show_receipt_button.grid(row=1, column=3, pady=8)

    reset_button = tk.Button(Display.root,
                             text="Clear order",
                             command=lambda: Display.clear_order(sizes_frame),
                             width=20,
                             height=2)
    reset_button.grid(row=2, column=3, pady=8)

    # We update everything after all the widgets are loaded
    Display.update_breakdown()
