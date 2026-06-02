name = input("Enter Student Name: ")
marks = int(input("Enter Marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"

print("\nStudent Report")
print("Name :", name)
print("Marks :", marks)
print("Grade :", grade)