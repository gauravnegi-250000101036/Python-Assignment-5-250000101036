# Assignment No. 5
# Question No. 27
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("sample.txt", "w") as file:
    file.write("Python File Handling")
with open("sample.txt", "r") as file:
    print("Current position:", file.tell())
    file.read(6)
    print("Position after reading 6 characters:", file.tell())
