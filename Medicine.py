
import database

def add_new_medicine():
    print("\n--- ADD MEDICINE ---")

    name = input("Enter medicine name: ")
    dosage = input("Enter dosage (e.g. 1 tablet): ")
    reminder_time = input("Enter reminder time (HH:MM AM/PM): ")

    if not name.strip() or not dosage.strip() or not reminder_time.strip():
        print("Please fill all details!")
        return

    database.add_medicine(name, dosage, reminder_time)
    print("\nMedicine added successfully!")

def view_schedule():
    print("\n--- MEDICINE SCHEDULE ---")

    medicines = database.get_medicines()

    if not medicines:
        print("No medicines found!")
        return

    for med in medicines:
        print("----------------------")
        print("ID:", med[0])
        print("Medicine:", med[1])
        print("Dosage:", med[2])
        print("Reminder:", med[3])
        print("Status:", med[4])

def mark_medicine_taken():
    view_schedule()

    try:
        medicine_id = int(input("\nEnter Medicine ID: "))
        medicines = database.get_medicines()

        if any(med[0] == medicine_id for med in medicines):
            database.mark_taken(medicine_id)
            print("Medicine marked as Taken!")
        else:
            print("Invalid Medicine ID!")

    except ValueError:
        print("Please enter a valid ID.")
  
