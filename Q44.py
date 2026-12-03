# Assignment No. 5
# Question No. 44
# Python Programming Assignment - B.Tech CSE (2nd Year)

import os

filename = input("Enter file name to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted successfully.")
else:
    print("File does not exist.")
