# Assignment No. 5
# Question No. 7
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    lines = file.readlines()
print("Total lines:", len(lines))
