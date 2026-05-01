import hashlib
import os

class DataRedundancySystem:
    def __init__(self, filename="database.txt"):
        self.filename = filename
        self.hash_set = set()

        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                for line in file:
                    data = line.strip()
                    if data:
                        self.hash_set.add(self.generate_hash(data))

    def generate_hash(self, data):
        return hashlib.sha256(data.encode()).hexdigest()

    def add_data(self, data_entry):
        data_hash = self.generate_hash(data_entry)

        if data_hash in self.hash_set:
            print("Duplicate entry detected. Data not added.")
            return

        with open(self.filename, "a") as file:
            file.write(data_entry + "\n")

        self.hash_set.add(data_hash)
        print("Data added successfully.")

    def display_data(self):
        print("\nStored Data:")
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                for line in file:
                    print(line.strip())


system = DataRedundancySystem()

while True:
    print("\n1. Add Data")
    print("2. View Data")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        data = input("Enter data: ")
        system.add_data(data)

    elif choice == "2":
        system.display_data()

    elif choice == "3":
        break

    else:
        print("Invalid choice")