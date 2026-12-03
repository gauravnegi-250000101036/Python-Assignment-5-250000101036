# Assignment No. 5
# Question No. 33
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    data = file.read()
digits = sum(1 for char in data if char.isdigit())
special = sum(1 for char in data if not char.isalnum() and not char.isspace())
print("Digits:", digits)
print("Special characters:", special)
