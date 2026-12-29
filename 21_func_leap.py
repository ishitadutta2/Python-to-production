#is_leap(year): check for a leap year.

def is_leap(year):
    if year % 100 == 0:
        return year % 400 == 0
    return year % 4 == 0

year = int(input("Enter a year : "))

print(is_leap(year))