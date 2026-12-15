print("Welcome to Student Management System")
print("===== STUDENT MARKS MANAGEMENT =====")

name = input("Enter Student Name: ")

mark1 = int(input("Enter Tamil Mark: "))
mark2 = int(input("Enter English Mark: "))
mark3 = int(input("Enter Python Mark: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\n===== STUDENT RESULT =====")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)

if mark1 >= 35 and mark2 >= 35 and mark3 >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")
if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: D")