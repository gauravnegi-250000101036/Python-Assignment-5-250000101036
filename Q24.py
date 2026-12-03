# Assignment No. 5
# Question No. 24
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("sample.txt", "w") as file:
    file.write("Python file handling example.")
with open("sample.txt", "r+") as file:
    print("Existing data:", file.read())
    file.write("\\nNew data added using r+ mode.")
print("r+ allows both reading and writing.")
