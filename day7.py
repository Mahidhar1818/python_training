#################### A2B4C6 AaBbBbCcCcCc #####################
# s=input("Enter the string:")
# result = ""
# i = 0
# while i < len(s):
#     if s[i].isalpha():
#         char = s[i]
#         i += 1
#         num = ""
#         while i < len(s) and s[i].isdigit():
#             num += s[i]
#             i += 1
#         count = int(num)
#         for j in range(count):
#             if j%2 == 0:
#                 result += char.lower()
#             else:
#                 result += char.upper()
# print("Output:",result)

# li=[10,25,35,40]
# l=li[0]
# for i in li:
#     if i>l:
#         l=i
# print(l)
# li=[1,2,3,4,5,7,8,9,10]
# target=9
# for i in range(len(li)):
#     for j in range(i+1,len(li)):
#         if li[i]+li[j]==target:
#             print([i,j])

# numbers = [4, 2, 7, 1, 9, 5]
# target = 7
# found = False
# for i in range(len(numbers)):
#     if numbers[i] == target:
#         print(f"Target found at index {i}")
#         found = True
#         break
# if not found:
#     print("Target not found")

####### two pointer ###########
# number=[10,15,16,18,20]
# n=len(number)
# for i in range(n//2):
#     number[i],number[n-1-i]=number[n-1-i],number[i]
# print(number)
####### palindrome #############
# s = input("Enter the string:")
# left = 0
# right = len(s) - 1
# is_palindrome = True
# while left < right:
#     if s[left] != s[right]:
#         is_palindrome = False
#         break
#     left += 1
#     right -= 1
# print(is_palindrome)
######## Good Morning Students dooG gninroM stnedutS ###############
s = input("Enter a string: ")
result = ""
for i in s.split():
    result += i[::-1] + " "
print("Output:", result)