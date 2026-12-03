# Assignment No. 5
# Question No. 25
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("sample.txt", "w+") as file:
    file.write("This is written using w+ mode.")
    file.seek(0)
    print(file.read())
print("w+ allows reading and writing, and clears old content when opened.")
