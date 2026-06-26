name = input("Enter name: ")
age = input("Enter age: ")

with open("student.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Age: " + age + "\n")