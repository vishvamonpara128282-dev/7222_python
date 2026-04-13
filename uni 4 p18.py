values = input("Enter numbers separated by comma: ")

lst = [int(x) for x in values.split(",")]
tup = tuple(lst)

print("List =", lst)
print("Tuple =", tup)
