# Assignment No. 5
# Question No. 10
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    lines = file.readlines()
for line in reversed(lines):
    print(line, end="")
