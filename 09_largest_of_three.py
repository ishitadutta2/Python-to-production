#Find the largest of three numbers.

a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))

if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c

print("Largest =", largest)