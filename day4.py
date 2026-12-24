######################### TPO SIR ##############################
# ABCDEF
# ABCDE
# ABCD
# ABC
# AB
# A
# for i in range(6,0,-1):
#     for j in range(i):
#         print(chr(65+j),end="")
#     print()

# python python python python 
# python python python python 
# python python python python 
# python python python python 
# for i in range(1,5):
#     for j in range(4):
#         print("python",end=" ")
#     print()
################ LISTS #####################
# stu=["mahi","mani","sai","kiran"]
# print(stu)
# stu.append("siva")
# print(stu)
# stu.remove("sai")
# print(stu)
# stu.insert(2,"sai")
# print(stu)
# stu.pop(3)
# print(stu)
# stu.sort()
# print(stu)
# stu.reverse()
# print(stu)
# stu.clear()
# print(stu)  
# print(len(stu))
# print(stu.count("mahi"))
# print(stu.index("mani"))
# print(stu.copy())
# print(stu[0:3])
####### update list by slicing ########
# stu=["mahi","mani","sai","kiran"]
# stu[0:2]=["rock","paper"]
# print(stu)
##### take input from user and use for loop to print the list #####
# a=[]
# n=int(input("Enter the number of students:"))
# for i in range(n):
#     name=input("Enter the name of student:")
#     a.append(name)
# print(a)
###### insert first by using append #########
# items = ["sai", "mahi", "mani", "kiran"]
# items.reverse()
# items.append("siva")
# items.reverse()
# print(items)
# items.extend(["rock", "paper"])
# print(items)

#### pop last element from the list and print it ####
# items = ["sai", "mahi", "mani", "kiran"]
# y=items.pop()
# print(y)
# print(items)
##### sort the list in ascending order and print it ####
# items = ["sai", "mahi", "mani", "kiran"]
# items.sort()
# print(items)
##### sort the list in descending order and print it ####
# items = ["sai", "mahi", "mani", "kiran"]
# items.sort(reverse=True)
# print(items)

# name=['m','o','h','a','n']
# name.sort()
# print(name)
# name.sort(reverse=True)
# print(name)

## list traversal ##
# stu=['ram','sam','tom','jam']
# for i in stu:
#     print(stu)
# for i in range(1,len(stu)):
#     print(stu[i])
# i=0
# while i<len(stu):
#     print(stu[i])
#     i+=1
###### sum of numbers in list ########
# li=[10,20,30,40]
# sum=0
# for i in li:                                              #sum of list elements using for loop
#     sum=sum+i
# print(sum)
# i=0
# while i<len(li):                                            #sum of list elements using while loop
#     sum=sum+li[i]
#     i=i+1
# print(sum)
############### name first letter #####################
# name=input()
# i=name[0]
# for i in range(1,6):
#     for j in range(i):
#         print(name[0],end="")
#     print()
# ### take two strings first letter od first dtring last letter of second string and vice versa####
# n1=input()   # mahi
# n2=input()   # mani
# n3=""
# i=0
# j=len(n2)-1
# while i<len(n1) or j>=0:
#     if i<len(n1):
#         n3+=n1[i]
#         i+=1
#     if j>=0:
#         n3+=n2[j]
#         j-=1
# print(n3)
##### largest and smallest number in the list###
# li=[10,20,30,40]
# large=small=li[0]
# for i in li:
#     if i>large:
#         large=i
#     if i<small:
#         small=i
# print("smallest number:",small)
# print("largest number:",large)
############# NESTED LIST ###############################
# student=[
#     ["rahul",85,90],
#     ["mani",95,98],
#     ["mahi",92,93]
# ]
# print(student[0])                          
# print(student[0][1])
# print(student[2][0])
#o/p ['rahul', 85, 90]
# 85
# mahi
############ list traversal ##################
# student=[
#     ["rahul",85,90],
#     ["mani",95,98],
#     ["mahi",92,93]
# ]
# for i in student:
#     for j in i:
#         print(j,end=" ")
#     print()
######## read a list from the user  ###################
# li=[]
# for i in range(1,6):
#     li.append(int(input()))
# print(li)
############# append square of a number ##################
# li=[]
# for i in range(1,6):
#     li.append(i*i)
# print(li)
############ even number in list ######################
# number=[1,2,3,4,5,6,7,8,9,10]
# even=[i for i in number if i%2==0]
# print(even)
################ search element in list ################
# items = ["sai", "mahi", "mani", "kiran"]
# search = "sai"
# if search in items:
#     print(search, "item found")
# else:
#     print(search, "item not found")
############## removing duplicate values and printing the number only single time #############
# li=[1,2,3,4,4,4,5,5,7,8,9,10]
# unique=[]
# for num in li:
#     if num not in unique:
#         unique.append(num)
# print(unique)
######### second largest number ##########
# li=[1,2,3,4,4,4,5,5,7,8,9,10]
# large = float('-inf')
# second = float('-inf')
# for num in li:
#     if num > large:
#         second = large
#         large = num
#     elif num != large and num > second:
#         second = num
# print("second largest number:", second)
# print("largest:",large)
############## ABC BCD , XYZ YZA ################
# str=input()
# j=""
# for i in str:
#     if ord(i)<90:
#         j+=chr(ord(i)+1)
#     elif ord(i)==90:
#         j+=chr(ord(i)-25)
# print(j)
##### i love python I Love Python ##########3
# text=input()
# print(text.tittle())
#### which elements will give the sum of target element#######3
# li=[1,2,3,4,5,7,8,9,10]
# target=9
# for i in range(len(li)):
#     for j in range(i+1,len(li)):
#         if li[i]+li[j]==target:
#             print([i,j])
