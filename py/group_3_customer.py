import re
from tkinter import messagebox
from group_3_database import Database

class Customer():
    def __init__(self):
       # Initialising customer details to be filled later on
        self.first_name = ""
        self.last_name = ""
        self.phone = ""
        self.email = ""
        self.street = ""
        self.town = ""
        self.eircode = ""

    # Generating a customer id using their own details mixed up 
    def generate_customer_id(self):
        return self.first_name[:5] + self.last_name[:5] + self.email[:5] + f".{len(self.first_name) ** len(self.last_name) * len(self.email)}"

    def customer_json(self):
       # Converting customer details to a format that can be saved in a database
        return {
          # Returning customer details as a dictionary
            "first_name": self.first_name,
            "last_name": self.last_name,
            "phone": self.phone,
            "email": self.email,
            "street": self.street,
            "town": self.town,
            "eircode": self.eircode,
            "id": self.generate_customer_id()
        }

    def save_customer(self):
      # Saving customer details into the database
        customers = Database.read_json_database("group_3_customers.json")
        customer_id = self.generate_customer_id()
        if customer_id not in customers:
          # If not, adding the customer to the database
            customers[customer_id] = self.customer_json()
            Database.save_json_database("group_3_customers.json", customers)
          # Showing success message
            messagebox.showinfo("Success!", "Customer has been successfuly registered into the database. Opening the order menu")
        else:
          # If customer already exists, showing a message
            messagebox.showinfo("Success!", "Customer already exists in the database, opening the order menu")

    # Registering customer details provided by the user
    def register_customer_details(self, customer_details, registration_frame, display_menu):
      # List to store validation errors
        errors = []
      # Validating all information
        if not re.match(r"^[a-zA-Z\s]{1,30}$", customer_details["first_name"]):
            errors.append("- First name is invalid")
        if not re.match(r"^[a-zA-Z\s]{1,30}$", customer_details["last_name"]):
            errors.append("- Last name is invalid")
        if not re.match(r"^[a-z0-9_.]+@[a-z0-9]+\.[a-z]{1,10}$", customer_details["email"]):
            errors.append("- Email is invalid (test@gmail.com)")
        if not re.match(r"^\+[0-9]{1,3}\([0-9]{2}\)[0-9]{7}$", customer_details["phone"]):
            errors.append("- Phone is invalid (+xxx(xx)xxxxxxx)")

        if customer_details["delivery"]:
            if not re.match(r"^[a-zA-Z0-9\s]{1,100}$", customer_details["address"]):
                errors.append("- Address is invalid")
            if not re.match(r"^[a-zA-Z\s]{1,30}$", customer_details["town"]):
                errors.append("- Town is invalid")
            if not re.match(r"^[a-zA-Z\s]{1,30}$", customer_details["county"]):
                errors.append("- County is invalid")
            if not re.match(r"^[A-Z0-9]{7}$", customer_details["eircode"]):
                errors.append("- Eircode is invalid [T12VEF6]")
              
      # If there are validation errors
        if len(errors) > 0:
            messagebox.showerror("Error", "\n".join(errors))
        else:
            self.first_name = customer_details["first_name"]
            self.last_name = customer_details["last_name"]
            self.phone = customer_details["phone"]
            self.email = customer_details["email"]
           # If delivery is selected, assigning delivery details
            if customer_details["delivery"]:
                self.street = customer_details["address"]
                self.town = customer_details["town"]
                self.county = customer_details["county"]
                self.eircode = customer_details["eircode"]
          # Saving customer details, closing registration frame, and displaying menu
            self.save_customer()
            registration_frame.destroy()
            display_menu()