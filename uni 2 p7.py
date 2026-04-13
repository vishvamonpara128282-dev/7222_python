age = int(input("Enter age: "))

if age < 12:
    print("You are Kid")
elif age <= 17:
    print("You are Teenager")
elif age <= 60:
    print("You are Adult")
else:
    print("You are Senior Citizen")
