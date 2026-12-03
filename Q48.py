# Assignment No. 5
# Question No. 48
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

path = input("Enter file or directory path: ")
if os.path.exists(path):
    print("Path exists.")
    print("Size in bytes:", os.path.getsize(path))
else:
    print("Path does not exist.")
