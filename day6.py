# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# min_val = int(input("Enter min range: "))
# max_val = int(input("Enter max range: "))
# primes = [num for num in range(min_val, max_val + 1) if is_prime(num)]
# if not primes:
#     print("No prime numbers found.")
# else:
#     n = 2
#     while 4 * (n - 1) < len(primes):
#         n += 1
#     grid = [[None] * n for _ in range(n)]
#     coords = []
#     # Top: Left to Right
#     for col in range(n):
#         coords.append((0, col))
#     # Right: Top to Bottom
#     for row in range(1, n - 1):
#         coords.append((row, n - 1))
#     # Bottom: Left to Right
#     for col in range(n):
#         coords.append((n - 1, col))
#     # Left: Bottom to Top
#     for row in range(n - 2, 0, -1):
#         coords.append((row, 0))
#     values = primes + [0] * (len(coords) - len(primes))
#     for (r, c), val in zip(coords, values):
#         grid[r][c] = val
#     width = max(2, len(str(max(values))))
#     for row in grid:
#         print(" ".join(
#             " " * width if val is None else f"{val:>{width}}"
#             for val in row
#         ))
######### TPO SIR ##########
# for i in range(1,6):
#     print(" "*(5-i),end="")
#     for j in range(1,i+1):
#         print("A" ,end="")
#     for k in range(i-1,0,-1):
#         print("A" ,end="")
#     print()
# for l in range(1,4):
#     print("  A   A  ")
# for m in range(9):
#     print("A", end="")
# print()
######## FUNCTION ###########
# def welcome():
#     print("hi")
# welcome()
# welcome()
############### CALCULATOR ############
# def mat(a,b):
#     print("Addition:",c=a+b)
#     print("Subtraction:",c=a-b)
#     print("Multiplication:",c=a*b)
#     print("Division:",c=a/b)
# mat(10,20)
############ EVEN OR ODD #############
# def num(a):
#     if a%2==0:
#         print("Even")
#     else:
#         print("Odd")
# num(10)
###### GREETINGS ###########
# def gm(name):
#     print("Good Morning:",name)
# gm("mahi")
####### STUDENT DETAILS #######
# def stu(name,marks):
#     print("Student Name:",name)
#     print("Marks:",marks)
# stu("Mahi",95)
# stu("Mani",98)
######### RETURN FUNCTION #############
# def add(a,b):
#     return a+b
# result=add(10,20)
# print("result:",result) 
#### SQUARE #########
# def sq(num):
#     return num*num
# result=sq(10)
# print("Square:",result) 
# print("result:",result-10)
# print("result:",result+20)
#### DEFAULT PARAMETER ##########
# def greet(name="student"):
#     print("Hello",name)
# greet()
# greet("mahi")
# greet("mani")
########## keyword arguments #############
# def key(name,age,marks):
#     print("name:",name)
#     print("Age:",age)
#     print("Marks:",marks)
# key(name="mahi",age=19,marks=95)
############# *args ############
# def add(*number):
#     for i in range(0,len(number)):
#         print(number[i])
# add(19,20,30,40,50,60,70,80)
############## average ########
# def avg(*marks):
#     total=0
#     av=0
#     for i in marks:
#         total+=i
#     av=total/len(marks)
#     print(f"{av:.2f}")
#     return av
# avg(90,92,93)
####### **kwargs ########
# def student(**kwargs):
#     print(kwargs)
# student(name="rahul",age=18,marks=92,city="narasaraopet",course="cse")

# def student(**kwargs):
#     print("name:",kwargs['name'])
#     print("Age:",kwargs['age'])
#     print("city:",kwargs['city'])
# student(name="rahul",age=20,city="bangalore")

# def student(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# student(name="rahul",age=20,city="bangalore")
########### BILL ##############
# def student(**kwargs):
#     total=0
#     for key, value in kwargs.items():
#         print(f"{key} : {value}")
#         total+=value
#     print("------------------")
#     print("Total Bill:",total)
#     print("------------------")
# student(computer=10000,mouse=2000,shirt=2000)
# N       N 
# N N     N 
# N   N   N 
# N     N N 
# N       N 
# for i in range(5):
#     for j in range(5):
#         if j == 0 or j == 4 or i == j:
#             print("N", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# M       M 
# M M   M M 
# M   M   M 
# M       M 
# M       M 
# for i in range(5):
#     for j in range(5):
#         if (j == 0) or (j == 4) or (i == 0 and j==0)or(i==1 and j==1)or(i==2 and j==2)or(i==1 and j==3):
#             print("M", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# for i in range(5):
#     for j in range(5):
#         if (j == 0) or (i == 2) or (i==0) or ( i == 1 and j ==4 ):
#             print("P",end=" ")
#         else:
#             print(" ", end=" ")
#     print()
########### LAMDA ########
# square=lambda num:num*num
# print(square(5))

# even=lambda num:"even" if num%2==0 else "odd"
# print(even(10))

# large=lambda a,b: a if a > b else b 
# print(large(2,4))
######### BUILT IN FUNCTONS ############
# number=[10,20,30]
# result=[]
# for num in number:
#     result.append(num+5)
# print(result)
# def add_five(num):
#     return num+5
### MAP ############
# result=map(add_five,number)
# print(list(result))
# res=list(map(lambda num: num + 5, number))
# print(res) 

########### converting lower to upper ############
# str=["mahi","mani"]
# def uppercase(s):
#     return s.upper()
# re=map(uppercase,str)
# print(list(re))
# def capital(m):
#     return m.capitalize()
# rs=map(capital,str)
# print(list(rs))
###### FILTER #######
# number=[10,20,30,40,50]
# r=[]
# for num in number:
#     if num>25:
#         r.append(num)
# print(r)
# def check(num):
#     return num>25
# r=filter(check,number)
# print(list(r))        
# def even(num):
#     return num%2==0
# r=filter(even,number)
# print(list(r)) 
# def odd(num):
#     return num % 2 != 0
# r = filter(odd, number)
# print(list(r)) 
########## ZIP #############
name=["mahi","mani","nani"]
age=[19,11,20]
marks=[92,95,90]
for name,age,marks in zip(name,age,marks):
    print(name,age,marks)
############### variable scope ##############
