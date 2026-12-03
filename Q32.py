# Assignment No. 5
# Question No. 32
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    data = file.read()
upper = sum(1 for char in data if char.isupper())
lower = sum(1 for char in data if char.islower())
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
