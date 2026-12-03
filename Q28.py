# Assignment No. 5
# Question No. 28
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("sample.txt", "w") as file:
    file.write("Python File Handling")
with open("sample.txt", "r") as file:
    file.seek(7)
    print("Position after seek:", file.tell())
    print("Remaining text:", file.read())
