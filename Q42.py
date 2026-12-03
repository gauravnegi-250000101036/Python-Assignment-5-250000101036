# Assignment No. 5
# Question No. 42
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

filename = input("Enter file name: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("Size in bytes:", os.path.getsize(filename))
else:
    print("The specified file does not exist.")
