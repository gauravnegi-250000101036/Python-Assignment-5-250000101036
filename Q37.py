# Assignment No. 5
# Question No. 37
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
character = input("Enter starting character: ")
with open(filename, "r") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
