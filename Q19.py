# Assignment No. 5
# Question No. 19
# Python Programming Assignment - B.Tech CSE (2nd Year)

number = int(input("Enter a number: "))
with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\\n")
print("Multiplication table saved in table.txt.")
