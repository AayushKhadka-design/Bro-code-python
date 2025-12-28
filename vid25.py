# Dictionary
capital = {"Nepal":"Kathmandu",
           "China":"beijing",
           "Bhutan":"Thimpu",
           "japan ":"Tokyo"}

# print(capital.get("Nepal"))
# print(capital.get("india"))
# print(capital.get("nepal"))

# if capital.get("Nepal"):
#     print("capital found")
# else:
#     print("capital not found.")
# capital.update({"Germany":"Berlin"})
# capital.update({"Nepal":"Pokhara"})
# capital.pop("Nepal")
# capital.popItem()

# print(capital)

# keys = capital.keys()
# print(keys)
# for key in keys:
#     print(key)




# values = capital.values()
# print(values)
# for value in values:
#     print(value)

items = capital.items()
print(items)
for key ,value in  items :
    print(key,value)