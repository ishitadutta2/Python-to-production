#is_prime(n): check whether a number is prime.

def is_prime(n):
    if n<2:
        return True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number : "))

print("Prime :",is_prime(n))