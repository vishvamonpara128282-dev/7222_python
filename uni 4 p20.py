n = int(input("How many names: "))

with open("names.txt", "w") as f:
    for i in range(n):
        name = input("Enter name: ")
        f.write(name + "\n")

print("Names stored successfully")
