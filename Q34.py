# Assignment No. 5
# Question No. 34
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
word = input("Enter word: ")
with open(filename, "r") as file:
    words = file.read().split()
count = sum(1 for item in words if item.lower() == word.lower())
print("Occurrences:", count)
