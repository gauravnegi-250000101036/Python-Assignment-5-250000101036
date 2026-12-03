# Assignment No. 5
# Question No. 46
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

directory = input("Enter directory path: ")
if os.path.isdir(directory):
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory does not exist.")
