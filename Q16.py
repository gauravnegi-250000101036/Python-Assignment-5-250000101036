# Assignment No. 5
# Question No. 16
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("mode_demo.txt", "w") as file:
    file.write("This text is written in write mode.\\n")
with open("mode_demo.txt", "a") as file:
    file.write("This text is added in append mode.\\n")
with open("mode_demo.txt", "r") as file:
    print(file.read())
print("Write mode replaces old content; append mode adds content at the end.")
