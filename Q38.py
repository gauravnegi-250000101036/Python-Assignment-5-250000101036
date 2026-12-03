# Assignment No. 5
# Question No. 38
# Python Programming Assignment - B.Tech CSE (2nd Year)

source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
with open(source, "r") as file:
    data = file.read()
with open(destination, "w") as file:
    file.write(data.upper())
print("Uppercase content saved in", destination)
