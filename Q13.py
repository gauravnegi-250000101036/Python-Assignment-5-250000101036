# Assignment No. 5
# Question No. 13
# Python Programming Assignment - B.Tech CSE (2nd Year)

lines = ["Python Programming\\n", "File Handling\\n", "B.Tech CSE"]
with open("lines.txt", "w") as file:
    file.writelines(lines)
print("Multiple lines written successfully.")
