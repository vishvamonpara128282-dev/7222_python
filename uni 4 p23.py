text = input("Enter text: ")

words = text.split()
freq = {}

for w in words:
    w = w.lower()
    freq[w] = freq.get(w, 0) + 1

for key in sorted(freq):
    print(key, ":", freq[key])
