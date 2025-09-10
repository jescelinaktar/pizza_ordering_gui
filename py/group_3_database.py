import json
import os
from tkinter import messagebox


class Database():
  # These two constants store the folder name that contains all the database files and the name of all the databases that will be checked and validated when the program starts
  FOLDER = "databases"
  DATABASES = ["group_3_customers.json", "group_3_orders.json", "group_3_products.json"]

  # The function read_json_database reads json data from the file called filename.
  @staticmethod
  def read_json_database(filename):
    with open(f"{Database.FOLDER}/{filename}", "r") as file:
      data = json.load(file)
      return data

  # The function save_json_database saves json data from a file called filename
  @staticmethod
  def save_json_database(filename, data):
    with open(f"{Database.FOLDER}/{filename}", "w") as file:
      json.dump(data, file, indent=2)

  # The function save_plain_text saves plain text to a file called filename
  @staticmethod
  def save_plain_text(filename, text):
    with open(filename, "w", encoding="utf-8") as file:
      file.write(text)

  # The function check_databases checks if the database files in 'Databases' exist in the 'Folder', if any of the database files don't exist it creates an empty json file for them. It also checks if the database files contain valid json data and if any file doesnt it shows an error message.  The function returns true if the database files are valid and if they are not it returns false.
  @staticmethod
  def check_databases():
    for database_filename in Database.DATABASES:
      database_path = f"{Database.FOLDER}/{database_filename}"
      if not os.path.isfile(database_path):
        with open(database_path, "w") as file:
          file.write("{}")  # We write empty json database
        messagebox.showwarning(
            "Database error",
            f"The database file {database_filename} was created because it didn't exist"
        )
      else:
        try:
          file = json.loads(open(database_path, "r").read())
        except:
          messagebox.showerror(
              "Database error",
              f"The database {database_filename} is not valid json")
          return False
    return True

  # The functions provide the functionality to read, write and check the validity of json database files
