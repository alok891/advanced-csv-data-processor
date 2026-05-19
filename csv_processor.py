import pandas as pd
import os

FILE_NAME = "students.csv"

# --------------------------------------------
# Create CSV File if not exists
# --------------------------------------------
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["ID", "Name", "Age", "City"])
    df.to_csv(FILE_NAME, index=False)

# --------------------------------------------
# Load CSV Data
# --------------------------------------------
def load_data():
    return pd.read_csv(FILE_NAME)

# --------------------------------------------
# Save CSV Data
# --------------------------------------------
def save_data(df):
    df.to_csv(FILE_NAME, index=False)

# --------------------------------------------
# View Records
# --------------------------------------------
def view_records(df):
    if df.empty:
        print("\nNo Records Found")
    else:
        print("\n===== ALL RECORDS =====")
        print(df)

# --------------------------------------------
# Add Record
# --------------------------------------------
def add_record(df):

    try:
        id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        city = input("Enter City: ")

        new_record = pd.DataFrame({
            "ID": [id],
            "Name": [name],
            "Age": [age],
            "City": [city]
        })

        df = pd.concat([df, new_record], ignore_index=True)

        save_data(df)

        print("\nRecord Added Successfully")

    except:
        print("\nInvalid Input")

# --------------------------------------------
# Search Record
# --------------------------------------------
def search_record(df):

    name = input("Enter Name to Search: ")

    result = df[df["Name"].str.lower() == name.lower()]

    if result.empty:
        print("\nRecord Not Found")
    else:
        print("\n===== SEARCH RESULT =====")
        print(result)

# --------------------------------------------
# Delete Record
# --------------------------------------------
def delete_record(df):

    id = input("Enter ID to Delete: ")

    new_df = df[df["ID"].astype(str) != id]

    if len(df) == len(new_df):
        print("\nRecord Not Found")
    else:
        save_data(new_df)
        print("\nRecord Deleted Successfully")

# --------------------------------------------
# Update Record
# --------------------------------------------
def update_record(df):

    id = input("Enter ID to Update: ")

    index = df[df["ID"].astype(str) == id].index

    if len(index) == 0:
        print("\nRecord Not Found")
        return

    print("\nEnter New Details")

    name = input("New Name: ")
    age = input("New Age: ")
    city = input("New City: ")

    if name:
        df.loc[index, "Name"] = name

    if age:
        df.loc[index, "Age"] = age

    if city:
        df.loc[index, "City"] = city

    save_data(df)

    print("\nRecord Updated Successfully")

# --------------------------------------------
# Sort Records
# --------------------------------------------
def sort_records(df):

    print("\nSort By:")
    print("1. Name")
    print("2. Age")
    print("3. City")

    choice = input("Enter Choice: ")

    if choice == "1":
        sorted_df = df.sort_values(by="Name")

    elif choice == "2":
        sorted_df = df.sort_values(by="Age")

    elif choice == "3":
        sorted_df = df.sort_values(by="City")

    else:
        print("\nInvalid Choice")
        return

    print("\n===== SORTED RECORDS =====")
    print(sorted_df)

# --------------------------------------------
# Export to Excel
# --------------------------------------------
def export_excel(df):

    file_name = "students.xlsx"

    df.to_excel(file_name, index=False)

    print(f"\nData Exported to {file_name}")

# --------------------------------------------
# Statistics
# --------------------------------------------
def show_statistics(df):

    if df.empty:
        print("\nNo Data Available")
        return

    print("\n===== STATISTICS =====")

    print("Total Records :", len(df))

    try:
        print("Average Age :", round(df["Age"].mean(), 2))
        print("Maximum Age :", df["Age"].max())
        print("Minimum Age :", df["Age"].min())
    except:
        print("Age Statistics Not Available")

# --------------------------------------------
# Main Program
# --------------------------------------------
while True:

    df = load_data()

    print("\n================================")
    print("     ADVANCED CSV PROCESSOR")
    print("================================")

    print("1. View All Records")
    print("2. Add Record")
    print("3. Search Record")
    print("4. Delete Record")
    print("5. Update Record")
    print("6. Sort Records")
    print("7. Export to Excel")
    print("8. Show Statistics")
    print("9. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        view_records(df)

    elif choice == "2":
        add_record(df)

    elif choice == "3":
        search_record(df)

    elif choice == "4":
        delete_record(df)

    elif choice == "5":
        update_record(df)

    elif choice == "6":
        sort_records(df)

    elif choice == "7":
        export_excel(df)

    elif choice == "8":
        show_statistics(df)

    elif choice == "9":
        print("\nThank You")
        break

    else:
        print("\nInvalid Choice")