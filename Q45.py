# Assignment No. 5
# Question No. 45
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

directory = input("Enter new directory name: ")
if not os.path.exists(directory):
    os.mkdir(directory)
    print("Directory created successfully.")
else:
    print("Directory already exists.")
