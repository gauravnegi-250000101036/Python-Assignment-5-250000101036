# Assignment No. 5
# Question No. 36
# Python Programming Assignment - B.Tech CSE (2nd Year)

filename = input("Enter file name: ")
with open(filename, "r") as file:
    words = file.read().split()
if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))
else:
    print("The file is empty.")
