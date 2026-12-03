# Assignment No. 5
# Question No. 29
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
position = int(input("Enter starting position: "))
with open(filename, "r") as file:
    file.seek(position)
    print(file.read())
