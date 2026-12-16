subjects = ("Maths", "English", "Physics", "Chemistry", "French")

print(subjects[0])
print(subjects[-1])
print(len(subjects))

# Tuples are immutable, so this will cause a TypeError:
# subjects[1] = "Artificial Intelligence"
