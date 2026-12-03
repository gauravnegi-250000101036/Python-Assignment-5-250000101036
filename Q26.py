# Assignment No. 5
# Question No. 26
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("sample.txt", "a+") as file:
    file.write("\\nNew line added using a+ mode.")
    file.seek(0)
    print(file.read())
print("a+ allows reading and appending.")
