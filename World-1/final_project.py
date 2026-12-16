employees = ["Alex", "Yash", "Rani", "Mina", "John"]
scores = [85, 42, 96, 67, 78]
for employee in employees:
print("Employee Name: ", employee)
print("Total Number of Employees: ", len(employees))
def calculate_average():
return sum(scores)/len(scores)
print("Average Score: ", calculate_average())
print("Highest Score: ", max(scores))
print("Lowest Score: ", min(scores))
print("Total Score: ", sum(scores))
print("Did all employees Score above 40? ", all( score > 40 for score in scores))
print("Did anyone score above 90? ", any(score>90 for score in scores))
for score in scores:
if score >= 90:
print("Excellent")
elif score >= 70:
print("Good")
elif score >= 40:
print("Average")
else:
print("Needs Improvement")
if calculate_average() >= 70:
print("Company Performance: Excellent")
else:
print("Company Performance: Needs Improvement")
final_report = {
"Total Employees" : len(scores),
"Average": calculate_average(),
"Highest": max(scores),
"Lowest": min(scores)
}

print("Final Report: ", final_report)
