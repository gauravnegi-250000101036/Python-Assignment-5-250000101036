# Assignment No. 5
# Question No. 35
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
word = input("Enter word to search: ")
with open(filename, "r") as file:
    data = file.read().split()
if word.lower() in [item.lower() for item in data]:
    print("Word exists in the file.")
else:
    print("Word does not exist in the file.")
