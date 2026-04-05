# Student Grade Calculator

name = input("Enter student name: ")

sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))
sub4 = float(input("Enter marks for Subject 4: "))
sub5 = float(input("Enter marks for Subject 5: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5

print("\n----- Result -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Grade:", grade)

highest = max(sub1, sub2, sub3, sub4, sub5)
lowest = min(sub1, sub2, sub3, sub4, sub5)

print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
if average >= 50:
    print("Status: Pass")
else:
    print("Status: Fail")