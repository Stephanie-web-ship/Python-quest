employees = ["Alex", "Sam", "Priya", "Maya"]
scores = [85, 42, 96, 67]
for employee in employees:
print("Employee name : ", employee)
def average_score():
return sum(scores)/len(scores)
print("Average of all scores: ", average_score())
print("Highest Score: ", max(scores))
print("Lowest Score: ", min(scores))
print("True" , all( score > 40 for score in scores ))
print("True", any(score > 90 for score in scores))
if average_score() >= 70:
print(" Team Performance: Good")
else :
print("Team Performance: Needs Improvement")
