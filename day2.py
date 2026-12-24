
#-------------------------------------------------------------
# age=int(input("enter your age:"))
# if age > 18:
#   print("eligible")
# else:
#    print("not eligible")
#-------------------------------------------------------------   
# rain = input("is it raining (True or False): ")#.strip().lower()
# if rain == "true":
#     print("take umbrella")
# else:
#     print("no need of umbrella")
#-------------------------------------------------------------
# hungry=input("Enter True or False:")#.strip().lower()
# if hungry == "true":
#     print("eat")
# else:
#     print("stay calm")
#-------------------------------------------------------------
# num=int(input("enter your num:"))
# if num%2==0:
#     print("even")
# else:
#     print("odd")
#-------------------------------------------------------------
# a=int(input("enter your num a:"))
# b=int(input("enter your num b:"))
# if a>b:
#     print("a is greater")
# else:
#     print("b is greater")
#-------------------------------------------------------------
# a=input("enter a password:")
# b=len(a)
# if b>=8:
#     print("strong pass")
# else:
#     print("weak pass")
#-------------------------------------------------------------
######################### ELIF #################################
# age=int(input("enter age:"))
# if age<13:
#     print("child")
# elif age<20:
#     print("teenager")
# elif age<60:
#     print("adult")
# else:
#     print("senior citizen")
#-------------------------------------------------------------
# marks=int(input("entre marks:"))
# if marks >90:
#     print("A grade")
# elif marks >=81 and marks<=90:
#     print("B grade")
# elif marks>=71 and marks<=80:
#     print("C grade")
# elif marks>=61 and marks<=70:
#     print("D grade")
# elif marks>=51 and marks<=60:
#     print("E grade")
# else:
#     print("FAIL")
#-------------------------------------------------------------
######################## calculator ############################
# a=int(input("enter your num a:"))
# b=int(input("enter your num b:"))
# op=input("enter your operator:")
# if op=="+":
#     print("Addition:",a+b)
# elif op=="-":
#     print("subtraction:",a-b)
# elif op=="*":
#     print("Multiplication:",a*b)
# elif op=="/":
#     print("Division:",a/b)
# elif op=="%":
#     print("Modular Division:",a%b)
# else:
#     print("invalid operator")
#-------------------------------------------------------------
####################### MATCH CASE ###########################
# option=int(input("Enter ur choice:"))
# match option:
#     case 1:
#         print("depodit money")
#     case 2:
#         print("withdraw money")
#     case 3:
#         print("check balance")
#     case 4:
#         print("exit")
#     case _:
#         print("invalid option")
#-------------------------------------------------------------
#     print("########## MENU ########################")
#     print("1.Biryani")
#     print("2.Panner Biryani")
#     print("3.chicken lolipop")
#     print("4.Fried rice")
#     print("5.stuffed")
#     item=input("Enter food item you like to taste(num):")
#     match item:
#         case "1":
#             print("Biryani is ready to serve")
#         case "2":
#             print("Panner Biryani is ready to serve")
#         case "3":
#             print("chicken lolipop is ready to serve")
#         case "4":
#             print("Fried rice is ready to serve")
#         case _:
#             print("invalid food id")
# print("Thank you visit again")
########### REPEAT MENU UNTIL USER SELECTS EXIT OPTION #####################
# while True:
#     print("########## MENU ########################")
#     print("1. Biryani")
#     print("2. Panner Biryani")
#     print("3. Chicken Lolipop")
#     print("4. Fried Rice")
#     print("5. Stuffed")
#     item = input("Enter food item you like to taste (num): ").strip()
#     match item:
#         case "1":
#             print("Biryani is ready to serve")
#         case "2":
#             print("Panner Biryani is ready to serve")
#         case "3":
#             print("Chicken Lolipop is ready to serve")
#         case "4":
#             print("Fried Rice is ready to serve")
#         case "5":
#             print("Stuffed")
#             break
#         case _:
#             print("Invalid food id")
# print("Thank you, visit again!")
#-------------------------------------------------------------
####################### LOOPS ############################
# for i in range(1,11):
#     print("number:",i)
#-------------------------------------------------------------
######################## TABLES ########################
#num=int(input("enter your num:"))
# for i in range(1,11):
#     print("num  x ",i, "=",num*i)
#-------------------------------------------------------------
######################## TABLES 1 to 10 ########################
# for i in range(1,11):
#     print("table of ",i)
#     for j in range(1,11):
#         print(i,"x",j,"=",i*j)
#-------------------------------------------------------------
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# for i in range(5):
#     for j in range(5):
#         print("* ",end="")
#     print()
#-------------------------------------------------------------
# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# for i in range(1,6):
    # print("* "*i)
#-------------------------------------------------------------
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 
# for i in range(1,6):
#     for j in range(1,i+1):
#         print( j ,end=" ")
#     print()
#-------------------------------------------------------------
# * * * * * * 
# * * * * * 
# * * * * 
# * * * 
# * * 
# * 
# for i in range(6,0,-1):
#     print("* "*i)
#-------------------------------------------------------------
# 1 2 3 4 5 6 
# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1 
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print( j ,end=" ")
#     print()
# #-------------------------------------------------------------
#     *
#    **
#   ***
#  ****
# for i in range(1,5):
#     print(" "*(5-i)+"*"*i)
#-------------------------------------------------------------
# *****
#  ****
#   ***
#    **
#     *
# for i in range(5,0,-1):
#     print(" "*(5-i)+"*"*i)
#-------------------------------------------------------------
# 1 2 3 4 5
# 1       5
# 1       5
# 1       5
# 1 2 3 4 5
# for i in range(1,6):
#     if i==1 or i==5:
#         print("1 2 3 4 5")
#     else:
#         print("1       5")
#-------------------------------------------------------------
# 1 2 3 4 5 6 7 8 9
# 1               9
# 1               9
# 1               9
# 1 2 3 4 5 6 7 8 9
# for i in range(1,6):
#     if i==1 or i==5:
#         print("1 2 3 4 5 6 7 8 9")
#     else:
#         print("1               9")
#-------------------------------------------------------------
# * * * * *
#     *    
#     *    
#     *    
#     *  
# for i in range(1,6):
#     if i==1 or i==5:
#         print("* * * * *")
#     else:
#         print("    *    ")
#-------------------------------------------------------------
################ TPO ##############################
#         1 
#       1 2 1 
#     1 2 3 2 1 
#   1 2 3 4 3 2 1 
# 1 2 3 4 5 4 3 2 1 
# for i in range(1,6):
#     for l in range (5-i):
#         print(" ",end=" ")
#     for m in range(1,i+1):
#         print(m,end=" ")
#     for j in range(i-1,0,-1):
#         print(j,end=" ")
#     print()

#-------------------------------------------------------------
#     1
#    121
#   12321
#  1234321
# 123454321
# for i in range(1,6):
#     print(" "*(5-i),end="")
#     for j in range(1,i+1):
#         print(j ,end="")
#     for k in range(i-1,0,-1):
#         print(k ,end="")
#     print()