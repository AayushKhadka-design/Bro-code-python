# Rock Paper Scissors game 
import random

options = ("rock","paper","scissors ")

computerPick = random.choice(options)
yourPick = input("Enter rock paper scissors : ") 

if(yourPick == "rock" and computerPick =="rock"):
    print("it is a draw ")
elif yourPick =="rock" and computerPick == "scissors":
    print("You won")


