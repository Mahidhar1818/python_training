name=input("Enter your name:")
age=int(input("enter your age:"))
m1=int(input("Enter subject 1 marks:"))
m2=int(input("Enter subject 2 marks:"))
m3=int(input("Enter subject 3 marks:"))
total=m1+m2+m3
average=total/3
print("---------------------------------------")
print("student name:",name)
print("age:",age)
print("total marks:",total)
print("average:",average)
if average > 35:
    print("PASS")
else:
    print("FAIL")
    

