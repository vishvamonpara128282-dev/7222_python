m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))

total = m1 + m2 + m3 + m4
percentage = total / 4

print("Total =", total)
print("Percentage =", percentage)

if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40:
    print("Result = FAIL")
    print("Grade = With Held")
else:
    print("Result = PASS")

    if percentage >= 75:
        print("Grade = A")
    elif percentage >= 60:
        print("Grade = B")
    elif percentage >= 50:
        print("Grade = C")
    else:
        print("Grade = D")
