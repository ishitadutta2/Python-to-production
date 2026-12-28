#Check whether someone is old enough to vote (18+).

age = int(input("Enter your age : "))

if age >= 18 :
    print("You are eligible to vote!")
elif age < 18 :
    print("You are not old enough!!!")