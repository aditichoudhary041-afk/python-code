# count=1
# while count <= 10:
#     print("hello world" )
#     count+=1



# i=1
# while i <=20:
#         print("msurn" , i)
#         i+=1

 #print number 1 to 5
 
# i = 1
# while i <= 5:
#     print(i)
#     i+=1

# print("loop end")

#reverse number 5 to 1

# i = 5
# while i >= 1:
#     print(i)
#     i-=1
# print('end reverse')    

#print number to 1 to 100
# i = 1
# while i<= 100:
#     print(i)
#     i+=1

#print reverse 100 to 1
# i = 100
# while i>= 1:
#     print(i)
#     i-=1

#print a table of 3
# i=1
# while i<=10:
#     print(3*i)
#     i+=1

#Print the elements of the following list using a loop:
# nums=[1, 4, 9, 16, 25, 36, 49, 64, 81, 100 , 95]
# heroes=["ironman" , "spiderman" , "superman"]
# idx=0
# while idx < len(heroes):
#     print(heroes[idx])
#     idx+=1


#Search for a number x in this tuple using a loop:

# nums=(1, 4, 9, 16, 25, 36, 49, 64, 81, 36 , 100)
# x=36
# i=0
# while i < len(nums):
#     if nums[i]==x:
#         print("found at index:" , i)
#     else:
#         print("finding...")
        
#     i+=1

#break & continue statement 
# 
#print the multiplication table of number n
# n=int(input("enter a  number :"))
# i=1
# while i<=10:
#   print(n, "*" , i , "=" ,n*i )
#   i+=1
 
 #break and  continue
# i = 1
# while i<=5:
#     print(i)
#     if(i==4):
#         break
#     i+=1
# print("end of loop")

#continue
# i=1
# while i<=10:
#     if(i%2==0):
#         i+=1
#         continue #skip
#     print(i)
    #i+=1


    #for traversing list,tuple,string
# list=[1, 2, 3, 4, 5]
# for el in list:
#         print(el)

# veggies=["potato" , "tomato", "ladyfinger"]
# for words in veggies:
#         print(words)

# tup=(1,2,3,4,5,6,7,8)
# for nums in tup:
#     print(nums)

# str="aditirohal"
# for char in str:
#    if(char=='o'):
#     print("o found")
#     break
#    print(char)

# print('END')

#print the element of the following list using the tuple
# num=[1,4,9,16,25,36,49,64,81,100]
# for el in num:
#     print(el)

#search for a number x in the tuple using the list
# tup=(1,4,9,16,25,36,49,64,81,100)
# x=49

# idx=0
# for el in tup:
#     if(el==x):
#         print('number found at idx=',idx)
#         break
#     idx+=1

#range
# seq=print(range(5))
# print(seq[0])
# print(seq[1])
# print(seq[2])
# print(seq[3])
# print(seq[4])

# seq=range(10)#range(stop)
# for i in seq:
#  print(i)

# seq=range( 2,10)#range(start,step)
# for i in seq:
#  print(i)

# seq=range(2,10,2)#range(start, stop , step)
# for i in seq:
#  print(i)

# seq=range(2,101,2)#range of even number 
# for i in seq:
#  print(i)

# seq=range(1,101,2)#range of odd number 
# for i in seq:
#  print(i)

#print number for 100 to 1 
# seq=range(1,101)
# for i in seq:
#  print(i)

#print number for 100 to 1
# for i in range(100,0,-1):
#     print(i)

# seq=range(100,0,-1)#second type
# for i in seq:
#   print(i)

#print a multiplication nuber of table n
# n=int(input("enter a number:"))
# for i in range(1,11):
#     print(n*i)

#pass statement
# for i in range(10):
#     pass

# print("some work")


#write a program to find the factorial of first n number(using while)
n=5

fact=1
i=1
while i<=n:
    fact*=i
    i+=1
print("factorial ",fact)


