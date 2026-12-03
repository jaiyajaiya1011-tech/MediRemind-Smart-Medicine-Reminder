
import database
import medicine

def main():
    database.create_table()

    while True:
        print("\n================================")
        print("       MEDIREMIND SYSTEM")
        print("================================")
        print("1. Add Medicine")
        print("2. View Medicine Schedule")
        print("3. Mark Medicine as Taken")
        print("4. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            medicine.add_new_medicine()

        elif choice == "2":
            medicine.view_schedule()

        elif choice == "3":
            medicine.mark_medicine_taken()

        elif choice == "4":
            print("Thank you for using MediRemind!")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
  
