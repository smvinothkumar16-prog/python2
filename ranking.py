
# Grade Checking

mark = int(input("Enter the marks: "))

if mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
elif mark >= 60:
    print("Grade D")
elif mark >= 50:
    print("Grade E")
else:
    print("Fail")


# Login Checking

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "12345":
        print("Login successful")
    else:
        print("Invalid password")
else:
    print("Invalid username")
