# Assignment No. 5
# Question No. 50
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

filename = "final_demo.txt"
with open(filename, "w") as file:
    file.write("This is a file handling demonstration.")
with open(filename, "r") as file:
    print("File content:", file.read())
print("File operation completed.")
os.remove(filename)
print("File deleted successfully.")
