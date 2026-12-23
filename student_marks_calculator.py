name = input("Enter student name: ")

telugu = int(input("Telugu marks: "))
english = int(input("English marks: "))
maths = int(input("Maths marks: "))
science = int(input("Science marks: "))
social = int(input("Social marks: "))

total = telugu + english + maths + science + social
percentage = total / 5

print("\n--- Result ---")
print("Name:", name)
print("Total:", total, "/ 500")
print("Percentage:", percentage, "%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 75:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")
