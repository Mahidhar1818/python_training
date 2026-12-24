# for i in range(1, 10):
#     k = i if i <= 5 else 10 - i          
#     for j in range(1, 11):
#         if j <= 5:                       
#             text = str(2 * j) if j <= k else ""
#             width = len(str(2 * j))
#         else:                           
#             m = 11 - j                  
#             text = str(2 * m - 1) if m <= k else ""
#             width = 1
#         print(text.rjust(width), end=" ")
#     print()


# number=[2,4,6,8,10,12,14,78,67,56,67,45,34,45,467,23,14,23,12,1]
# k=5
# window_sum=sum(number[:k])
# print(window_sum)
# for i in range(k,len(number)):
#     window_sum=window_sum-number[i-k]+number[i]
#     print(window_sum)

# class Hashmap:
#     def __init__(self):
#         self.size=10
#         self.table=[[] for _ in range(self.size)]
#     def hash_function(self,key):
#         return hash(key)%self.size
#     #insert a key
#     def insert(self,key,value):
#         index = self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0]==key:
#                 pair[1]=value
#                 return
#         self.table[index].append([key,value])
#             #search of key
#     def search(self,key):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0]==key:
#                 return pair[1]
#             return "Key is not found"
#     #delete a key
#     def delete(self,key):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0]==key:
#                 self.table[index].remove(pair)
#                 print("key deleted")
#                 return 
#             print("key not found")
# #display hash map
#     def display(self):
#         for bucket in self.table:
#             for pair in bucket:
#                 print(pair[0],":",pair[1])
# h=Hashmap()
# #insert
# h.insert("name","rahul")
# h.insert("age",23)
# h.insert("city","narasaraopet")
# #search
# print("hash map:")
# h.display()
# print("search",h.search("name"))
#update
# h.insert("age",27)
# print("update age:",h.search("age"))
#delete
# h.delete("city")
# print("after deletion:")
# h.display()

############ reverse a string ############
# s = "python"
# reverse_str = lambda x: x[::-1]
# print(reverse_str(s)) 
####### palindrome ################
# s = "madam"
# is_palindrome = lambda x: "palindrome" if x == x[::-1] else "not a palindrome"
# print(is_palindrome(s))
############ fibonacci ################
# n = 10
# a, b = 0, 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b


# n = 10
# a, b = 0, 1
# i = 0
# while i < n:
#     print(a, end=" ")
#     a, b = b, a + b
#     i += 1
################ number using function ##########
# def print_number(n):
#     if n == 6:
#         return
#     print(n)
#     print_number(n + 1)
# print_number(1)
############## facorial using function #################
# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f=f*i
#     return f
# print(fact(5))

# def factorial(n):
#     if n <= 1:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(5))

# number=[0,1,0,3,12]
# position=0
# for i in range(len(number)):
#     if number[i] !=0:
#         number[position]=number[i]
#         position+=1
# while position <len(number):
#             number[position]=0
#             position+=1
# print(number)
############### find the major number and its repeated count ##############
# num = [2,2,1,1,1,2,2]
# rep= 0
# maj= 0
# for i in num:
#     count = num.count(i)
#     if count > rep:
#         rep = count
#         maj = i
# print(maj)
# print(rep)

################# with intersection() function #############
# s={1,2,2,1}
# b={2,2}
# c=s.intersection(b)
# print(c)
################ without using intersection() function ###########
s=[1,2,2,1]
b=[2,2]
c=[]
for i in s:
    if i in b:
        c.append(i)
print(c)
###### length of longest substring ############
s = "abcabccba"
seen = set()
left = 0
maximum = 0
for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1
    seen.add(s[right])                     
    current_length = right - left + 1     
    maximum = max(maximum, current_length)  
print("Longest Substring Length:", maximum)