# Assignment No. 5
# Question No. 4
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
