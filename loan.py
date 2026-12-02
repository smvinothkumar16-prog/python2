age=int(input("enter your age:"))
salary=int(input("enter your salary:"))
if age>=18:
    if salary>=20000:
        print("eligible for loan")
    else:
        print("Not eligible:salary is low")
else:
        print("Not eligible: Age must be 18 or above")
