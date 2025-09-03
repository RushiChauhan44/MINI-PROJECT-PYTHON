import csv
import os

FILENAME = "transportation_data.csv"

# 1. Initialize CSV file if not exists
def initialize_file():
    if not os.path.exists(FILENAME):
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([
                "Customer Name", "Contact", "Email ID", 
                "Address", "Weight (kg)", 
                "Pick-up Point", "Destination"
            ])
        print("CSV file created successfully.")

# 2. Add record
def add_record():
    print("\nEnter Transportation Details:")
    name = input("Customer Name: ")
    contact = input("Contact Number: ")
    email = input("Email ID: ")
    address = input("Address: ")
    weight = input("Weight of Goods (kg): ")
    pickup = input("Pick-up Point: ")
    destination = input("Destination: ")

    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, contact, email, address, weight, pickup, destination])

    print("Record added successfully.\n")

# 3. Display all records
def display_records():
    print("\n--- All Transportation Records ---")
    if not os.path.exists(FILENAME):
        print("No records found.")
        return

    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))
    print("-----------------------------------\n")

# 4. Update a record
def update_record():
    contact_to_update = input("\nEnter the Contact Number of the record to update: ")
    if not os.path.exists(FILENAME):
        print("No records found.")
        return

    updated = False
    records = []

    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        headers = next(reader)
        records.append(headers)
        for row in reader:
            if row[1] == contact_to_update:
                print("Updating record:")
                name = input("New Customer Name: ")
                contact = input("New Contact Number: ")
                email = input("New Email ID: ")
                address = input("New Address: ")
                weight = input("New Weight of Goods (kg): ")
                pickup = input("New Pick-up Point: ")
                destination = input("New Destination: ")
                records.append([name, contact, email, address, weight, pickup, destination])
                updated = True
            else:
                records.append(row)

    if updated:
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(records)
        print("Record updated successfully.\n")
    else:
        print("No record found with that contact number.\n")

# 5. Delete a record
def delete_record():
    contact_to_delete = input("Enter the Contact Number to delete: ")
    if not os.path.exists(FILENAME):
        print("No records found.")
        return

    deleted = False
    records = []

    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        headers = next(reader)
        records.append(headers)
        for row in reader:
            if row[1] != contact_to_delete:
                records.append(row)
            else:
                deleted = True

    if deleted:
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(records)
        print("Record deleted successfully.\n")
    else:
        print("No record found with that contact number.\n")

# 6. Search by Contact Number
def search_by_contact():
    contact = input("Enter Contact Number to search: ")
    found = False
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[1] == contact:
                print(" | ".join(row))
                found = True
    if not found:
        print("No record found with that contact number.")
    input("\nPress Enter to return to the menu...")

# 7. Search by Name
def search_by_name():
    name = input("Enter Customer Name to search: ").lower()
    found = False
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0].lower() == name:
                print(" | ".join(row))
                found = True
    if not found:
        print("No record found with that name.")
    input("\nPress Enter to return to the menu...")

# 8. Search by Email
def search_by_email():
    email = input("Enter Email ID to search: ").lower()
    found = False
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[2].lower() == email:
                print(" | ".join(row))
                found = True
    if not found:
        print("No record found with that email.")
    input("\nPress Enter to return to the menu...")

# 9. Filter by Destination
def filter_by_destination():
    destination = input("Enter Destination to filter: ").lower()
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        print("\nMatching Records:")
        for row in reader:
            if row[6].lower() == destination:
                print(" | ".join(row))
    input("\nPress Enter to return to the menu...")

# 10. Filter by Pick-up Point
def filter_by_pickup():
    pickup = input("Enter Pick-up Point to filter: ").lower()
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        print("\nMatching Records:")
        for row in reader:
            if row[5].lower() == pickup:
                print(" | ".join(row))
    input("\nPress Enter to return to the menu...")

# 11. Filter by Weight Range
def filter_by_weight_range():
    try:
        min_weight = float(input("Enter Minimum Weight (kg): "))
        max_weight = float(input("Enter Maximum Weight (kg): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        print("\nMatching Records:")
        for row in reader:
            try:
                weight = float(row[4])
                if min_weight <= weight <= max_weight:
                    print(" | ".join(row))
            except:
                continue
    input("\nPress Enter to return to the menu...")

# 12. Export to a new CSV
def export_to_new_csv():
    new_filename = input("Enter new filename (e.g., export.csv): ")
    with open(FILENAME, mode='r') as infile, open(new_filename, mode='w', newline='') as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        for row in reader:
            writer.writerow(row)
    print(f"Records exported to {new_filename} successfully.")
    input("\nPress Enter to return to the menu...")

# 13. Import from another CSV
def import_from_csv():
    import_filename = input("Enter the CSV filename to import from: ")
    if not os.path.exists(import_filename):
        print("File not found.")
        return

    with open(import_filename, mode='r') as infile, open(FILENAME, mode='a', newline='') as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        next(reader)  # Skip header
        for row in reader:
            writer.writerow(row)
    print(f"Records imported from {import_filename} successfully.")
    input("\nPress Enter to return to the menu...")

# 14. Count total records
def count_records():
    count = -1  # to skip header
    with open(FILENAME, mode='r') as file:
        for _ in file:
            count += 1
    print(f"Total records: {count}")
    input("\nPress Enter to return to the menu...")

# 15. Display unique destinations
def display_unique_destinations():
    destinations = set()
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            destinations.add(row[6].strip().lower())
    print("Unique Destinations:")
    for dest in sorted(destinations):
        print(dest.title())
    input("\nPress Enter to return to the menu...")

# Main menu
def main_menu():
    initialize_file()
    while True:
        print("\n========= CHAUHAN'S TRANSPORT MENU =========")
        print("1. Add New Customer Record")
        print("2. Display All Records")
        print("3. Update a Record")
        print("4. Delete a Record")
        print("5. Search by Contact Number")
        print("6. Search by Name")
        print("7. Search by Email")
        print("8. Filter by Destination")
        print("9. Filter by Pick-up Point")
        print("10. Filter by Weight Range")
        print("11. Export to a new CSV")
        print("12. Import from another CSV")
        print("13. Count total records")
        print("14. Display unique destinations")
        print("15. Exit")
        
        choice = input("Enter your choice (1-15): ")
        
        if choice == "1":
            add_record()
        elif choice == "2":
            display_records()
        elif choice == "3":
            update_record()
        elif choice == "4":
            delete_record()
        elif choice == "5":
            search_by_contact()
        elif choice == "6":
            search_by_name()
        elif choice == "7":
            search_by_email()
        elif choice == "8":
            filter_by_destination()
        elif choice == "9":
            filter_by_pickup()
        elif choice == "10":
            filter_by_weight_range()
        elif choice == "11":
            export_to_new_csv()
        elif choice == "12":
            import_from_csv()
        elif choice == "13":
            count_records()
        elif choice == "14":
            display_unique_destinations()
        elif choice == "15":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 15.")

if __name__ == "__main__":
    main_menu()
