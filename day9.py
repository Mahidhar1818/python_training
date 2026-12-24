################# files ########################
# file=open("student.txt","w")
# file.write("name:Mohan\n")
# file.write("Age:19\n")
# file.write("course:python\n")
# file.close()
# print("Data saved successfully")


# file=open("student.txt","r")
# print(file.read())
# file.close()


# file=open("student.txt","a")
# file.write("city:Narasaraopet\n")
# file.close()
# print("added city")
################ csv files ######################
# import csv
# student=[
#     ["name","age","marks"],
#     ["mohan",27,100],
#     ["mahi",22,90]
# ]
# with open("student.csv","w",newline="") as file:
#     write=csv.writer(file)
#     write.writerows(student)
# print("csv file created")


# import csv
# with open("student.csv","r") as file:
#     reader=csv.reader(file)
#     for row in reader:
#         print(row)

#################### exception handling ########################
# try:
#     a=int(input("Enter the first number:"))
#     b=int(input("Enetr the second number:"))
#     result=a/b
#     print("result:",result)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except ValueError:
#     print("please enter number only")
# finally:
#     print("Program execution completed")
############# customised day #####################
# try:
#     age = int(input("Enter age: "))
#     if age < 18:
#         raise ValueError("You must be 18 or older!")
# except ValueError as e:
#     print("CUSTOM ERROR:", e)


############## json dumps ############
# import json
# student={
#     "name":"mahi",
#     "age":19,
#     "course":"python"
# }
# data=json.dumps(student)
# print(data)


# #### JSON using load ############
# import json
# data='{"name": "mahi", "age": 21, "course": "python"}'
# student=json.loads(data)
# print(student["name"])

###### math library Function ##############
# import math
# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.8))
# print(math.pi)
######## random library function #############
# import random
# number1=random.randint(1,100)
# number2=random.randint(1,100)
# print(number1,number2)
####### print name from list of names ########
# import random
# names=["mahi","naga","mani","nani"]
# n=random.choice(names)
# m=random.choice(names)
# print(n,m)

######## guessing the number is same to random or not ########
# import random
# n=int(input("Enter num b/w 1 to 10:"))
# def rnum(a):
#     num=random.randint(1,10)
#     print(num)
#     if num==a:
#         print("your assumption is correct🥳")
#     else:
#         print("your assumption is false☹️")
# rnum(n)
##### USING RANDOM METHOD FOR ROCK PAPER SCISSORS ######
# import random
# options = ["rock", "paper", "scissors"]
# computer = random.choice(options)
# user = input("Choose rock, paper or scissors: ").lower().strip()
# print("computer choice:", computer)
# print("your choice:", user)
# if user not in options:
#     print("Invalid choice")
# elif user == computer:
#     print("It's a tie!")
# elif (user == "rock" and computer == "scissors") or \
#      (user == "paper" and computer == "rock") or \
#      (user == "scissors" and computer == "paper"):
#     print("You win!")
# else:
#     print("Computer wins!")
################# date and time ####################
import datetime
today=datetime.date.today()
now=datetime.datetime.now()
print("current date and time: ",now)
print("Today's date:",today)
############## reverse the date ###############
import datetime
today=datetime.date.today()
now=datetime.datetime.now()
print("current date and time: ",now)
print("Today's date:",today.strftime("%d-%m-%Y"))
####### calculator with exception handling ##########
def cal(a,b):
    try:
        a=float(a)
        b=float(b)
        print("addition:",a+b)
        print("subtraction:",a-b)
        print("multiplication:",a*b)
        print(f"division:{a/b:.2f}")
        print("modulus:",a%b)
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except ValueError:
        print("please enter number only")
    finally:
        print("Program execution completed")
num1=input("enter number1:")
num2=input("enter number2:")
cal(num1,num2)