# Number guessing game

import random


low = 0
high = 100
is_Ingame =True
gameNum = random.randint(low,high)
guess = 0


print("-----------Welcome to number guessing game----------------")
while is_Ingame:
  
    guessNum = input(f"Enter the number between {low} and {high} : ")
    

    if guessNum.isdigit():
        guessNum = int(guessNum)
        if guessNum > high or guessNum < low:
            print(f"enter a number between {low} and {high}")
        elif guessNum > gameNum:
            print("the number is too high")
            guess += 1
        elif guessNum < gameNum:
            print("the number is too small")
            guess += 1

        else:
            print("you guessed it right ")
            print(f"you guessed it in {guess} guesses")
            is_Ingame = False
    
    
    else:
        print("please enter a valid number")

    