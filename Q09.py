# Assignment No. 5
# Question No. 9
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
word = input("Enter word to search: ")
with open(filename, "r") as file:
    for line in file:
        if word.lower() in line.lower():
            print(line, end="")
