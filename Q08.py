# Assignment No. 5
# Question No. 8
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    data = file.read()
print("Total words:", len(data.split()))
