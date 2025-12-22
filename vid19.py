#  Nested loop

# for x in range (3):
#   for y in range (1,11):
#     print(y , end = "")
#   print()
    

# rows = int(input("enter the no of  rows : "))
# columns = int(input("enter the no of columns : "))
# symbol = input("enter the symbol : ")

# for x in range (rows):
#     for y in range (1,columns+1):
#      print(symbol, end = "")
#     print()

# rows = 5
# columns = 1

# for x in range(rows):
#     columns +=1
#     for y in range (1,columns):
#         print("*" , end="")
#     print()

rows = 5
columns = 6

for x in range (rows):
        columns -= 1
        for y in reversed(range(1,columns+1)):
            print("*",end="")

        print()
        