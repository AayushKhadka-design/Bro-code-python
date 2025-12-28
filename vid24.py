#python quiz game

questions = ["What is the world's largest ocean?",
             "What country has the most islands?",
             "Which planet is closest to the sun?",
             "What is the chemical symbol for Iron?"]
options =[["A. Atlantic ocean ","B. Pacific ocean ","C. Indian ocean","D. Chinese ocean"],["A. Iceland","B. Sweden","C.Ireland","D. maldives"],["A.Earth","B. Venus ","C. Mars","D. Mercury"],["A.Fe","B. Na","C.Ir","D. I"]]

answers =["B","B","D","A"] 
guesses = []
score = 0
q_number = 0

for question in questions:
    print(question)
    for option in options[q_number]:
        print(option)
    guess = input("guess the option :").upper()
    guesses.append(guess)
    if guess == answers[q_number]:
        print('correct')
        score =+1

    else:
        print("incorrect")

    q_number +=1


print("-------------------")
print("       RESULTS     ")
print("-------------------")

for answer in answers:
    print(answer ,end=' ')
   
print()
for guess in guesses:
    print(guess,end=" ")

print()
score = (score /len(questions))*100
print(f"Your score is {score}%")
