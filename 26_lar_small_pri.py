numbers = [4, 9, 2, 7]
largest = smallest = numbers[0]
total = 0

for n in numbers:
    if n < smallest:
        smallest=n
    if n > largest:
        largest=n
    total+=n

print("Largest =",largest)
print("Smallest =",smallest)
print("Total =",total)