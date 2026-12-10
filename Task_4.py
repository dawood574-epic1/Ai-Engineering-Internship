employees = [
    (101, "Alice", 50000),
    (102, "Bob", 65000),
    (103, "Charlie", 45000)
]

search_id = int(input("Enter an employee ID: "))

found = False

for employee in employees:
    if employee[0] == search_id:
        print("Employee ID:", employee[0])
        print("Employee name:", employee[1])
        print("Salary:", employee[2])
        found = True
        break

if found == False:
    print("Employee not found.")  