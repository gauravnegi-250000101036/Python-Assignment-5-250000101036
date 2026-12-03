# Assignment No. 5
# Question No. 47
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

path = input("Enter path: ")
if os.path.isfile(path):
    print("The path represents a file.")
elif os.path.isdir(path):
    print("The path represents a directory.")
else:
    print("The path does not exist.")
