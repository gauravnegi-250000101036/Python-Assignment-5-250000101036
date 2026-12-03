# Assignment No. 5
# Question No. 2
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    data = file.read()
    print(data)
