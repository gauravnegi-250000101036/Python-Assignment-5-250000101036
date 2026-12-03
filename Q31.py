# Assignment No. 5
# Question No. 31
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    data = file.read()
vowels = "aeiouAEIOU"
count = sum(1 for char in data if char in vowels)
print("Number of vowels:", count)
