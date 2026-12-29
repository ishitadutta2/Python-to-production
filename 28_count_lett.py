#Exercise 3: count letters

text = input("Enter a text : ")

counts = {}

for ch in text:
    counts[ch] = counts.get(ch ,0) + 1

print("Letter counts :",counts)