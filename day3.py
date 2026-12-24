# i=1
# while i<=10:
#         print(i,"num")
#         i+=1

# i=1
# while i<=20:
#         if i%2==0:
#             print(i,"is even")
#         i+=1

# av=5
# x=int(input("how many candys u want:"))
# i=1
# while i<=x:
#     if i>av:
#         break
#     print("candy")
#     i+=1   
# print("bye")
    
# for i in range(3,101):
#     if i%3==0 or i%5==0:
#         continue    
#     print(i)

# for i in range(1,6):
#     if i==3:
#         pass
#     print(i)
##################### STRINGS #####################
# name="mahi"
# city='"amaravathi"'
# new="M"+name[1:]  #it cannot be change directly because string is immutable, a new string is created by slicing and concatenating
# print(name[0:4])
# print(name[1:3])
# print(name[2:3])
# print(name[3:4])
# print(name[-1])
# print(name[-2])
# print(name[-3])
# print(name[-4:])
# print(new)
# print(city)
################### METHODS #####################
# name="mahidhar" 
# print(name.upper())
# na="MAHIDHAR"
# print(na.lower())
# n="mahidhar"
# print(n.capitalize())
# print(n[1:4])
# print(n.replace("mahi","MAHI"))
# m="            mani                       "
# print(m.strip())

# n="i a am a good boy"
# m=n.split(" ")
# print(m)

# a=['i', 'a', 'am', 'a', 'good', 'boy']
# b=" ".join(a)
# print(b)


# name="mahidhar"
# b=len(name)
# print("the length of the string is:",b)
# for i in range(b):
#     print(i,name[i])    

################# vowels #####################
# name="mahidhar"
# count=0
# for i in name:
#     if i=="a" or i=="i"or i=="u" or i=="e" or i=="o":
#         count=count+1
# print("the number of vowels in the string is:",count)

################# consonants #####################
# name = "mahidhar"
# count = 0
# for i in name:
#     if i == "a" or i == "i" or i == "u" or i == "e" or i == "o":
#         count = count
#     else:
#         count = count + 1
# print("the number of consonants in the string is:", count)

#################### REVERSE #####################
# name = "mahidhar"
# reverse=" "
# for i in name:
#     reverse=i+reverse
# print("the reverse of the string is:",reverse)

#################### palindrome #####################
# name = input("Enter a string:")
# reverse=" "
# for i in name:
#     reverse=i+reverse
# print("the reverse of the string is:",reverse)
# if name==reverse:
#     print("the string is palindrome")
# else:
#     print("the string is not palindrome")

##################### palindrome using slicing #####################
# name = input("Enter a string:")
# if name==name[::-1]:
#     print("the string is palindrome")
# else:
#     print("the string is not palindrome")

##################count the characters repeated in a string#####################
# word="swiss"
# for i in word:
#     print(i,"appears",word.count(i),"times")
###################### chacracters repeated more than one time in a string #####################
# word="swiss"
# for i in word:
#     if word.count(i)>1:
#         print(i,"appears",word.count(i),"times")
###### reverse a list using slicing ######
# a=['a','b','c','d','e']
# print(a[::-1])
####### reverse a list using reverse() method ######
# a="abcde fghij klmno pqrst uvwxyz"
# b=a.split()
# print(b)
# b.reverse()
# print(b)
### read list and print the elements in reverse order using for loop ###
# a=['a','b','c','d','e']
# for i in range(len(a)-1,-1,-1):
#     print(a[i])   

