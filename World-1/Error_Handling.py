try:
    age = int(input("Enter your age: "))
    predicted_age = int(age + 1)
    print(f"Next year age will be {predicted_age}")

except ValueError:
    print("Please enter a valid number!")
