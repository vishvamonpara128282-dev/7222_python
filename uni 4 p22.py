total = 0
count = 0

with open("numbers.txt", "r") as f:
    for line in f:
        num = int(line.strip())   # line → number
        print(num)
        total += num
        count += 1

print("Total =", total)
print("Average =", total / count)
