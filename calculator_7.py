# Python Calculator

first_num = int(input("Enter your first number : "))
second_num = int(input("Enter your second number : "))
operator = input("Enter the operator(+,-,*,/,**,%) : ")
if operator == "+" :
    print(f"{first_num} {operator} {second_num} = {first_num + second_num} ") 
elif operator == "-" :
        print(f"{first_num} {operator} {second_num} = {first_num - second_num} ") 
elif operator == "*" :
       print(f"{first_num} {operator} {second_num} = {first_num * second_num} ") 
elif operator == "/" :
        print(f"{first_num} {operator} {second_num} = {first_num / second_num} ") 
elif operator == "**" :
    print(f"{first_num} {operator} {second_num} = {first_num ** second_num} ") 
elif operator == "%" :
       print(f"{first_num} {operator} {second_num} = {first_num % second_num} ") 
else:
    print(f"Your have entered wrong operator {operator}")

    