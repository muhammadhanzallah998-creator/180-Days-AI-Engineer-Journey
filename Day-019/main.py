# Day 019 — AI Engineer Journey

# Strings are immutable
name = "ali"
print(name.upper())

name = "ALI"
print(name.lower())

text = "welcome to python"
print(text.title())

text = "welcome TO PYTHON"
print(text.capitalize())

name = "   Ali   "
print(name.strip())

text = "I love Java"
print(text.replace("Java", "Python"))

text = "I love Python"
print(text.split())

words = ["I", "love", "Python"]
print(" ".join(words))

text = "I love Python"
print(text.find("Python"))

text = "banana"
print(text.count("a"))

email = "ali@gmail.com"
print(email.startswith("ali"))

email = "ali@gmail.com"
print(email.endswith(".com"))

number = "12345"
print(number.isdigit())

number = "12345abc"
print(number.isdigit())

name = "Muneeb"
print(name.isalpha())

username = "Ali123"
print(username.isalnum())
