age = int(input("Enter your age: "))
if age < 18:
    print("Not Eligible")
elif age <= 30:
    print("Premium = Rs.5000")
elif age <= 45:
    print("Premium = Rs.7000")
elif age <= 60:
    print("Premium = Rs.10000")
else:
    print("Not Eligible")
