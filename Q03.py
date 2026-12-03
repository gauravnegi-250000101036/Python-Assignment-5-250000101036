# Assignment No. 5
# Question No. 3
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    print(file.read(10))
