# 2D list

# fruits =      ["apple","orange","banana","litchi","kiwi","coconut"]
# vegetable =   ["potato","carrot","onion","cabbage"]
# meats =       ["chicken","pork","beef","fish"]

# groceries =[fruits,vegetable,meats]
# groceries = [["apple","orange","banana","litchi","kiwi","coconut"], 
#              ["potato","carrot","onion","cabbage"],  
#              ["chicken","pork","beef","fish"]]

# print(groceries[1][3])


# for collection in groceries:
#     for x in collection:
#         print(x,end =" ")
#     print()



number_pad = [[1,2,3]
              ,[4,5,6]
              ,[7,8,9]
              ,["*",0,"#"]]


for row in number_pad:
    for column in row:
        print(column ,end=" ")
    print()       
