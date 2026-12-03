# Assignment No. 5
# Question No. 15
# Python Programming Assignment - B.Tech CSE (2nd Year)

text = input("Enter additional text: ")
with open("notes.txt", "a") as file:
    file.write("\\n" + text)
print("Text appended successfully.")
