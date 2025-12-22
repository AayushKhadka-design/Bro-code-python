# Python weight calculator

# weight = float(input("Enter your weight in kg  : "))
# unit = input("Enter the unit ( gm or ton) : ")

# if unit == "gm":
#     print(f"{weight}kg = {weight*1000}unit ")
# elif unit == "ton":
#      print(f"{weight}kg = {weight/1000}unit ")
# else:
#      print(f"{unit} is not valid unit")


# second type of weight calculator

weight = float(input("Enter your weight  : "))
unit = input("Enter the unit kilogram or pound ( K or L) : ")

if unit == "K":
    print(f"The weight in pounds = {round(weight* 2.205 , 2)}pounds")
elif unit == "L":
    print(f"The weight in pounds = { round(weight/ 2.205 ,2)}kg ")
else:
    print(f"{unit} is invaild unit")

