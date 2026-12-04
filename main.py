

from datetime import date

TAX_RATE = 0.18
PASS_MARK = 35
ELIGIBLE_LIMIT = 75
WARNING_LIMIT = 60

CATEGORIES = ["Food", "Travel", "Utilities", "Stationery", "Other"]

SUBJECTS = ["Maths", "Science", "English", "History", "Computer"]


expenses = []
people = []
students = []
bills = []

total_days = 0


def get_number(message):
    while True:
        try:
            number = float(input(message))
            if number >= 0:
                return number
            print("Enter a positive number.")
        except ValueError:
            print("Invalid input. Enter a number.")


def get_name(message):
    while True:
        name = input(message).strip()
        if len(name) >= 2 and name.replace(" ", "").isalpha():
            return name
        print("Enter a valid name.")


def show_menu(title, options):
    print("\n-----", title, "-----")
    for i in range(len(options)):
        print(i + 1, ".", options[i])



def add_expense():
    description = input("Enter expense description: ")
    
    print("Categories:", CATEGORIES)
    category = input("Enter category: ").capitalize()

    if category not in CATEGORIES:
        print("Invalid category.")
        return

    amount = get_number("Enter amount: ")

    if amount == 0:
        print("Amount must be greater than zero.")
        return

    expense = {
        "description": description,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses available.")
        return

    print("\n----- ALL EXPENSES -----")

    for i, expense in enumerate(expenses, start=1):
        print(i, expense["description"],
              expense["category"], expense["amount"])


def expense_summary():
    if len(expenses) == 0:
        print("No expenses available.")
        return

    total = 0
    category_total = {}

    for expense in expenses:
        total += expense["amount"]
        category = expense["category"]

        if category not in category_total:
            category_total[category] = 0

        category_total[category] += expense["amount"]

    print("\n----- EXPENSE SUMMARY -----")

    for category, amount in category_total.items():
        print(category, ":", round(amount, 2))

    print("Grand Total:", round(total, 2))


def expense_menu():
    while True:
        show_menu("EXPENSE MANAGEMENT",
                  ["Add Expense", "View Expenses",
                   "Expense Summary", "Back"])

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            expense_summary()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")




def set_total_days():
    global total_days

    while True:
        days = get_number("Enter total working days: ")

        if days >= 1 and days.is_integer():
            days = int(days)

            if any(p["present"] > days for p in people):
                print("Total days cannot be less than days already attended.")
                continue

            total_days = days
            print("Working days saved.")
            break

        print("Enter at least 1 whole day.")


def mark_attendance():
    if total_days == 0:
        print("Set total working days first.")
        set_total_days()

        if total_days == 0:
            return

    name = get_name("Enter person name: ")
    person_id = input("Enter ID: ").strip()

    if not person_id.isalnum():
        print("ID must contain letters or numbers only.")
        return

    for person in people:
        if person["id"].lower() == person_id.lower():
            print("ID already exists.")
            return

    present = get_number("Enter days present: ")

    if not present.is_integer() or present > total_days:
        print("Invalid attendance days.")
        return

    person = {
        "name": name,
        "id": person_id,
        "present": int(present)
    }

    people.append(person)
    print("Attendance recorded successfully!")


def attendance_percentage(present):
    return round((present / total_days) * 100, 2)


def attendance_status(percentage):
    if percentage >= ELIGIBLE_LIMIT:
        return "Eligible"
    elif percentage >= WARNING_LIMIT:
        return "Warning"
    else:
        return "Shortage"


def view_attendance():
    if len(people) == 0:
        print("No attendance records.")
        return

    print("\n----- ATTENDANCE REPORT -----")

    for person in people:
        percentage = attendance_percentage(person["present"])

        print("Name:", person["name"])
        print("ID:", person["id"])
        print("Present:", person["present"])
        print("Attendance:", percentage, "%")
        print("Status:", attendance_status(percentage))
        print("----------------------")


def attendance_summary():
    if len(people) == 0:
        print("No records available.")
        return

    percentages = []

    for person in people:
        percentages.append(
            attendance_percentage(person["present"])
        )

    print("Total People:", len(people))
    print("Average Attendance:",
          round(sum(percentages) / len(percentages), 2), "%")


def attendance_menu():
    while True:
        show_menu("ATTENDANCE MANAGEMENT",
                  ["Set Working Days", "Mark Attendance",
                   "View Attendance", "Attendance Summary", "Back"])

        choice = input("Enter choice: ")

        if choice == "1":
            set_total_days()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            attendance_summary()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")



def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= PASS_MARK:
        return "E"
    else:
        return "F"


def add_student():
    name = get_name("Enter student name: ")

    marks = []

    for subject in SUBJECTS:
        mark = get_number("Enter marks in " + subject + ": ")

        if mark > 100:
            print("Marks cannot be above 100.")
            return

        marks.append(mark)

    total = sum(marks)
    average = total / len(SUBJECTS)
    percentage = (total / (len(SUBJECTS) * 100)) * 100

    grade = calculate_grade(percentage)

    if any(mark < PASS_MARK for mark in marks):
        result = "FAIL"
    else:
        result = "PASS"

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }

    students.append(student)

    print("\n----- REPORT CARD -----")
    print("Name:", name)

    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i], ":", marks[i])

    print("Total:", total)
    print("Average:", round(average, 2))
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)
    print("Result:", result)


def class_summary():
    if len(students) == 0:
        print("No student records.")
        return

    total_percentage = 0
    topper = students[0]

    for student in students:
        total_percentage += student["percentage"]

        if student["percentage"] > topper["percentage"]:
            topper = student

        print(student["name"],
              student["percentage"], "%",
              student["grade"], student["result"])

    average = total_percentage / len(students)

    print("\nClass Average:", round(average, 2), "%")
    print("Topper:", topper["name"])
    print("Topper Percentage:", round(topper["percentage"], 2), "%")


def grading_menu():
    while True:
        show_menu("GRADING SYSTEM",
                  ["Add Student Marks", "View Class Summary", "Back"])

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            class_summary()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")



def calculate_discount(subtotal):
    if subtotal >= 10000:
        return 0.15
    elif subtotal >= 5000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    else:
        return 0


def create_bill():
    customer = get_name("Enter customer name: ")

    items = []
    subtotal = 0

    print("Enter 'done' when all items are added.")

    while True:
        name = input("Enter item name: ").strip()

        if name.lower() == "done":
            break

        if not name:
            print("Item name cannot be empty.")
            continue

        price = get_number("Enter item price: ")

        if price <= 0:
            print("Price must be greater than zero.")
            continue

        quantity = get_number("Enter quantity: ")

        if quantity < 1 or not quantity.is_integer():
            print("Quantity must be a whole number.")
            continue

        quantity = int(quantity)
        total = round(price * quantity, 2)

        item = {
            "name": name,
            "price": price,
            "quantity": quantity,
            "total": total
        }

        items.append(item)
        subtotal += total

    if len(items) == 0:
        print("No items added. Bill cancelled.")
        return

    subtotal = round(subtotal, 2)

    discount_rate = calculate_discount(subtotal)
    discount = round(subtotal * discount_rate, 2)

    taxable = round(subtotal - discount, 2)
    tax = round(taxable * TAX_RATE, 2)
    grand_total = round(taxable + tax, 2)

    bill = {
        "bill_no": "B-" + str(len(bills) + 1),
        "date": str(date.today()),
        "customer": customer,
        "items": items,
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "grand_total": grand_total
    }

    bills.append(bill)

    print("\n========== INVOICE ==========")
    print("Bill Number:", bill["bill_no"])
    print("Date:", bill["date"])
    print("Customer:", customer)

    for item in items:
        print(item["name"], item["price"],
              "x", item["quantity"], "=", item["total"])

    print("-----------------------------")
    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("Tax:", tax)
    print("GRAND TOTAL:", grand_total)
    print("=============================")


def view_bills():
    if len(bills) == 0:
        print("No bills available.")
        return

    print("\n----- BILLING REPORT -----")

    for bill in bills:
        print("Bill:", bill["bill_no"])
        print("Customer:", bill["customer"])
        print("Date:", bill["date"])
        print("Grand Total:", bill["grand_total"])
        print("----------------------")


def billing_menu():
    while True:
        show_menu("BILLING SYSTEM",
                  ["Create Bill", "View All Bills", "Back"])

        choice = input("Enter choice: ")

        if choice == "1":
            create_bill()
        elif choice == "2":
            view_bills()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")



def save_report():
    print("\n1. Expense Report")
    print("2. Attendance Report")
    print("3. Grading Report")
    print("4. Billing Report")

    choice = input("Choose report: ")

    if choice == "1":
        filename = "expense_report.txt"
        data = str(expenses)
    elif choice == "2":
        filename = "attendance_report.txt"
        data = str(people)
    elif choice == "3":
        filename = "grading_report.txt"
        data = str(students)
    elif choice == "4":
        filename = "billing_report.txt"
        data = str(bills)
    else:
        print("Invalid choice.")
        return

    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(data)

        print("Report saved successfully:", filename)

    except OSError:
        print("Unable to save report.")


def reports_menu():
    while True:
        show_menu("REPORTS", ["Save Report", "Back"])

        choice = input("Enter choice: ")

        if choice == "1":
            save_report()
        elif choice == "2":
            break
        else:
            print("Invalid choice.")



def main():
    while True:
        print("\n====================================")
        print(" EXPENSE | ATTENDANCE | GRADING | BILLING")
        print("====================================")

        print("1. Expense Management")
        print("2. Attendance Management")
        print("3. Grading System")
        print("4. Billing System")
        print("5. View Reports")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            expense_menu()
        elif choice == "2":
            attendance_menu()
        elif choice == "3":
            grading_menu()
        elif choice == "4":
            billing_menu()
        elif choice == "5":
            reports_menu()
        elif choice == "6":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


# Start program
if __name__ == "__main__":
    main()
