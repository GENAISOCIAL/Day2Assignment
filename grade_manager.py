students = []

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

def add_student():
    # Name validation - empty not allowed
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty. Try again.")
        return

    # Check for duplicate name
    for s in students:
        if s["name"].lower() == name.lower():
            print(f"'{name}' already exists. Use a different name or add surname.")
            return

    # Mark validation - handles abc, empty, 105, -5
    mark_input = input("Enter mark (0-100): ").strip()
    if not mark_input:
        print("Mark cannot be empty. Try again.")
        return

    try:
        mark = float(mark_input)
    except ValueError:
        print("Invalid input! Please enter a number, not text.")
        return

    if mark < 0 or mark > 100:
        print("Invalid mark! Mark must be between 0 and 100.")
        return

    # Store as int if whole number, else float
    if mark.is_integer():
        mark = int(mark)

    students.append({"name": name, "mark": mark})
    print(f"Added: {name} - {mark} - Grade {get_grade(mark)}")

def show_results():
    if not students:
        print("No students added yet. Please add students first.")
        return

    print(f"\n{'Name':<15} {'Mark':<8} {'Grade':<5}")
    print("-" * 30)
    for s in students:
        print(f"{s['name']:<15} {s['mark']:<8} {get_grade(s['mark']):<5}")

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    print("-" * 30)
    print(f"Average: {average:.1f}    Highest: {max(marks)}    Lowest: {min(marks)}")

def main():
    while True:
        print("\n--- Student Grade Manager ---")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()