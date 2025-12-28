# Menu making program

foodItem ={
    "momo":100.50,
    "pizza":200.50,
    "hamburger":40.30,
    "cake":30.00,
    "biryani":45.90,
    "soda":10.99
}

carts =[]
total = 0

print("===========MENU==========")
for key,value in foodItem.items():
    print(f"{key:15} : ${value:.2f}")
print('==========================')

while True:
    food =input("enter the food items (q to quit): ").lower()
    if food == "q":
        break
    elif foodItem.get(food):
        carts.append(food)

print("----------YOUR CART------------")
for x in carts:
    print(x)
print("-------------------------------")

print()

for food in carts:
    total += foodItem.get(food)
print("-----------Your Bill--------------")
print(f"Your total bill is ${total}")
print("----------------------------------")



