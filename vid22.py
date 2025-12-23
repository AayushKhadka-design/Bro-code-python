# Shopping cart program


foods =[]
prices =[]
total = 0

while True :
    food = input("Enter a food (q to quit) : ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"enter the prices of {food} : $"))
        foods.append(food)
        prices.append(price)

print("----------YOUR SHOPPING CART BILL------------")
for food in foods :
    print(food, end=" ")

print()

for price in prices:
    print(price,end= " ")
    total += price

print()
print(f"The total price of the items is {total}")


# Print("commpleted")