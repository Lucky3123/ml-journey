# Marks Calculator

marks = [78, 85, 62, 90, 70, 88, 95, 55, 80, 72]

total = 0
for m in marks:
    total = total + m

average = total / len(marks)

print("Total marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A+")
elif average >= 80:
    print("Grade: A")
elif average >= 70:
    print("Grade: B")
elif average >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")

print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))