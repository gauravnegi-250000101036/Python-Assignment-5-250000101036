# Assignment No. 5
# Question No. 20
# Python Programming Assignment - B.Tech CSE (2nd Year)

with open("natural_numbers.txt", "w") as file:
    for number in range(1, 101):
        file.write(str(number) + "\\n")
print("First 100 natural numbers saved.")
