# Compound intrest calculator
import math

principalAmount = 0
intrestRate = 0
time = 0
finalAmount = 0
compoundIntrest = 0



principalAmount = int(input("Enter the principal amount : "))
while principalAmount <= 0:
    print("The principal amount cannot be negative or zero")
    principalAmount = int(input("Enter the principal amount : "))

print(f"your principal amount is ${principalAmount}")

intrestRate = float(input("Enter the intrest rate in float : "))
while intrestRate <= 0:
    print("The intrest rate cannot be negative or zero")
    intrestRate = float(input("Enter the intrest rate again : "))

print(f"your intrest rate is {intrestRate * 100}%")

time = float(input("Enter the time : "))
while time <= 0:
    print("The time cannot be negative or zero")
    time = float(input("Enter the time again : "))

print(f"your time is {time}years.")


finalAmount = principalAmount * math.pow(1+(intrestRate/12), time)
print(f"The final amount is ${finalAmount:.2f}")


compoundIntrest = finalAmount - principalAmount

print(f"The compound intrest is ${compoundIntrest:.2f}.")
