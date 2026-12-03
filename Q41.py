# Assignment No. 5
# Question No. 41
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

filename = input("Enter file name: ")
if os.path.isfile(filename):
    print("File exists.")
else:
    print("File does not exist.")
