# Assignment No. 5
# Question No. 14
# Python Programming Assignment - B.Tech CSE (2nd Year)

text = input("Enter text to save in file: ")
with open("user_text.txt", "w") as file:
    file.write(text)
print("Text saved successfully.")
