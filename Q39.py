# Assignment No. 5
# Question No. 39
# Python Programming Assignment - B.Tech CSE (2nd Year)

source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
with open(source, "r") as file:
    data = file.read()
with open(destination, "w") as file:
    file.write(data[::-1])
print("Reverse character content saved.")
