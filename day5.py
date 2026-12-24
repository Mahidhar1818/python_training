##### largest and smallest number in the list and diff between large and small ###
# li=[10,20,30,40]
# large=small=li[0]
# for i in li:
#     if i>large:
#         large=i
#     if i<small:
#         small=i
# print("smallest number:",small)
# print("largest number:",large)
# diff=large-small
# print("difference between the largest ans smallest:",diff)
################## PYTHON ###############
# name=input()
# for i in range(1,len(name)+1):
#     for j in range(i):
#         print(name[j],end=" ")
#     print()
############# prime numbers #################
# num = int(input())
# primes = []
# for number in range(2, num + 1):
#     for i in range(2, int(number ** 0.5) + 1):
#         if number % i == 0:
#             break
#     else:
#         primes.append(number)
# print(primes)
# total = 0
# for j in primes:
#     total = total + j
# print("sum of primes:", total)
# if total % 2 == 0:
#     print("sum is even")
# else:
#     print("sum is odd")
# idx = 0
# for row in range(1, len(primes) + 1, 2):
#     if idx >= len(primes):
#         break
#     print("   " * ((len(primes) - row) // 2), end="")
#     for k in range(row):
#         if idx < len(primes):
#             if primes[idx] < 10:
#                 print(" ", end="")
#             print(primes[idx], end=" ")
#             idx += 1
#     print()
####################### TUPLES ###################
# a=("apple","ball","cat")
# b=(10,20,30)
# print(20 in b)
# print(100 in b)
# c=("a1","b2","c3")
# print(type(a))
# print(type(b))
# print(a[0])
# print(b[2])
# print(a[0:2])
### concatenation ###w
# rea=a+b
# print(rea)
## repetation ##3
# mu=a*3
# print(mu)
### printing line by line
# for d in a:
#     print(d)
####### sets #######  
# a={'mahi','mani','hiii'}
# print(a)
##### addin elements ####
# a.add('bye')
# print(a)
# b={10,20,50}
# b.add(90)
# print(b)
############ union ###########
# a={10,20,40,60}
# b={2,3,56,20,40,89}
# print(a | b)
# c=a.union(b)
# print(c)
#### intersection ######
# print(a & b)
# d=a.intersection(b)
# print(d)
##### difference(a-b) ### 
# print(a-b)
# e=a.difference(b)
######## difference (b-a)#####
# print(b-a)
# f=b.difference(a)
################ dictionary ###########
# stu={
#     "name":"mahi",
#     "age":19,
#     "branch":"cse",
#     "sec":"d"
# }
# print(stu)
# print(stu['name'])
# print(stu.get("name"))
# print(stu.values())
# print(stu.keys())
# for i in stu.values():
#     print(i)
# stu["college"]="tec"
# print(stu)
# stu["college"]="iit"
# print(stu)
# stu.pop("age")
# print(stu)
############ COPRIMES ###############
# num = int(input())
# primes = []
# copri = []
# for number in range(2, num + 1):
#     for i in range(2, int(number ** 0.5) + 1):
#         if number % i == 0:
#             break
#     else:
#         primes.append(number)
# print(primes)
# for k in range(len(primes) - 1):
#     if primes[k + 1] - primes[k] == 2:
#         copri.append(primes[k], primes[k + 1])
# print(copri)
##### squares #########
# number=[1,2,3,4,5]
# sq={num:num*num for num in number}
# print(sq)
##### prime numbers #######
# prime_numbers={}
# for num in range(2,21):
#     count=0
#     for i in range(1,num + 1):                              
#         if num % i == 0:
#             count+=1
#         if count == 2:
#             prime_numbers[num]="prime"
# print(prime_numbers)
# stu = {
#     "s1": {
#         "name": "mahi",
#         "age": 19,
#         "marks": 92
#     },
#     "s2": {
#         "name": "nani",
#         "age": 24,
#         "marks": 95
#     },
#     "s3": {
#         "name": "naga",
#         "age": 22,
#         "marks": 93
#     },
#     "s4": {
#         "name": "mani",
#         "age": 11,
#         "marks": 98
#     }
# }
# print(stu)
# print(stu["s1"]["marks"])
# stu["s1"]["name"]="ram"
# print(stu["s1"]["name"])
# stu["s5"]={
#     "name":"ravi",
#     "age":15,
#     "marks":90
# }
# print(stu)
########## print key values side by side ######3
# for key, value in stu["s1"].items():
#     print(key,":", value) 
###### topper #########
# top_marks = 0
# topper = {}
# for key in stu:
#     if stu[key]["marks"] > top_marks:
#         top_marks = stu[key]["marks"]
#         topper = stu[key]
# print("Topper details:")
# for k, v in topper.items():
#     print(k, ":", v)
##### removing duplicates ##########
# number={10,20,10,30,20,40}
# unique=[]
# for num in number:
#     if num not in unique:
#         unique.append(num)
# print(unique)
############# frequency of the words ##############
sentence="python is easy and python is powerful"
words=sentence.split()
frequency={}
for read in words:
    if read in frequency:
        frequency[read] += 1
    else:
        frequency[read]=1
print(frequency)
