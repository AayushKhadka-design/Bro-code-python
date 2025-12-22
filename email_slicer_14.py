email = "aayushpoudelkhadka322@gmail.com"

index = email.index('@')
username = email[:index]
domain = email[index + 1:]
print(username)
print(domain)