# Assignment No. 5
# Question No. 40
# Python Programming Assignment - B.Tech CSE (2nd Year)

file1 = input("Enter first file name: ")
file2 = input("Enter second file name: ")
file3 = input("Enter output file name: ")
with open(file1, "r") as first:
    data1 = first.read()
with open(file2, "r") as second:
    data2 = second.read()
with open(file3, "w") as output:
    output.write(data1 + "\\n" + data2)
print("Files merged successfully.")
