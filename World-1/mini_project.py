employees = ["Alex", "Sam", "Priya", "John", "Maya"]

for employee in employees:
    print(employee)

def employee_count():
    return len(employees)

print("Total employees:", employee_count())

performance = [85, 92, 67, 95, 78]

highest = max(performance)
lowest = min(performance)
total = sum(performance)
average = total / len(performance)

print("Highest:", highest)
print("Lowest:", lowest)
print("Average:", average)
