import random


# options = ("rock ","paper","scissors")
# cards=["2","3","4","5","5","6","7","8","9","10","J","Q","K","A"]





# number = random.randint(1,7)
# number = random.random()
# print (number)
# option = random.choice(options)
# random.shuffle(cards)

# print(option)
# print(cards)


# Number gessing game 


low = 0
high = 100
guessCount = 0

guessNumber = int(input("Guess a number between 0 and 100 : "))
num = random.randint(low, high )


while not num == guessNumber:
    print("incorrect")
   
    if num < guessNumber :
        print("the number is too big .")
    else:
        print("The number is too small. ")
    
    guessNumber = int(input("Enter another number: "))
    
    guessCount += 1
print("Correct")
print(f"You took {guessCount} guesses to guess this number. ")





