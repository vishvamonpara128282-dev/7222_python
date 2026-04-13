num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime Number")
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print("Not Prime Number")
            break
    else:
        print("Prime Number")
