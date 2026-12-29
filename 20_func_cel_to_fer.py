#c_to_f(c): convert Celsius to Fahrenheit.

def c_to_f(c):
    return ((c*9)/5)+32

c = float(input("Enter celcious : "))

print("Ferenhite =",c_to_f(c))