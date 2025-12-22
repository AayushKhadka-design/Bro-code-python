# Temperature converter

temp = float(input("enter the temperature : "))
unit = input("enter the unit ( C or F) : ")

if unit == "C":
    print(f"The temperature in F is {(9/5)* temp + 32}F")
elif unit == "F":
    print(f"The temperature in C is {(5/9)* (temp - 32)}C")
else:
    print("Invalid unit")
    