# while loop

# name = input("Enter your name" )

# while name == "":
#     print("You didnot enter your name")
#     name = input("Enter your name")

#     print(f"Hello {name}")


# age = int(input("Enter your age : "))


# while age<0 or age > 100 :
#     print("Age cannot be in negative")
#     age = int(input("Enter your real age : "))

#     print(f"your age is {age}")


# food = input("enter a food you like : (press q to quit)")

# while not food == "q" :
#     print(f"You like {food}.")
#     food = input("enter another food to like : (q to quit)")

#     print("bye")


#  number guessing game 
# num = int(input("enter a num between 1 to 10 : "))

# while not num == 7:
#     print("you guessed it wrong")
#     num = int(input("Enter another num : "))

# print("You guessed it right")


food = input("enter a food : ")

while not food == "momo" :
    print("you guessed another food")
    food = input("enter another food : ")
    
print("you got it right")