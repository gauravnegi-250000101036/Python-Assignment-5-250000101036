# Assignment No. 5
# Question No. 12
# Python Programming Assignment - B.Tech CSE (2nd Year)

names = ["Aman", "Riya", "Rahul", "Priya", "Karan"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\\n")
print("Five student names saved.")
