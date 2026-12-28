#Add all the numbers from 1 to n.

n = int(input("Enter a number: "))

add = 0

for i in range(1,n+1):
    add+=i

print("Sum =",add)