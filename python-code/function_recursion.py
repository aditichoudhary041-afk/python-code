
#additon in function
from itertools import product
from operator import index
from string.templatelib import convert


def calsum(a,b):
    sum=a+b
    print(sum)
    return sum
calsum(10,20)

calsum(56,89)

#subtract in function
def cal_sub(a,b):
    sub=a-b
    print(sub)
    return sub
cal_sub(10,20)

def my_name(name):
    print("my name is " + name)
    return name
my_name("sachin")
my_name("anuj rohal")
my_name("reetu rohal")
my_name("aditi rohal")

def print_hello():
   print("hello")

print_hello()
print_hello()
print_hello()

#average of 3 numbers in function
def average(a,b,c):
    avg=(a+b+c)/3
    print(avg)
average(10,20,30)
average(10,12,13)
average(80,70,98)


print("aditi rohal",end="")
print("reetu rohal")

def cal_product(a,b):
    product=a*b
    print(product)
    return product
cal_product(10,20)
cal_product(7,2)

#w]WAF  to print the  lenght of a list (list is the parameter)
heroes=["thor", "ironman", "hulk","captain","american"]
cities=["delhi", "mumbai","jaipur","agra"]

print(heroes[0])
print(heroes[1])
def print_len(list):
    print("length of the list is:", len(list))

print_len(heroes)
print_len(cities)

#if i want to print the list  in one line
heroes=["thor", "ironman", "hulk","captain","american"]
cities=["delhi", "mumbai","jaipur","agra"] 

def print_list(list):
    for i in list:
        print(i, end=" ")
    print()  # for a new line

print_list(heroes)
print_list(cities)

#write a funtion to find the factorial of n(i is a parameter)
def cal_fact(n):
    fact=1
    for i in range(1 ,n+1):
        fact=fact*i
        print(fact)

cal_fact(5)
cal_fact(2)

#WAF to convert usd to inr
def convert(usd_val):
    inr_val=usd_val*83
    print(usd_val,"usd=", inr_val,"inr")

convert(1)  
convert(50) 

#WAF to check whether a number is even or odd
def num(n):
    if n%2==0:
        print("EVEN")
    else:
        print("ODD")

num(10)
num(11)


#RECURSION
def show(n):
    if n==0:
        return
    print(n)
    show(n-1)

show(5)

#factorial ussing rescursion
def fact(n):
    if(n==0 or n==1):
        return 1
    return fact(n-1)*n

print(fact(5))

#write a recursuive function to calculate the sum of first n natural numbers
def cal_sum(n):
    if (n==0):
        return 0
    return  cal_sum(n-1)+n

print(cal_sum(5))

#write a recursive function to print all element in  a list
#hint: use list index as a parameter

def print_list(list, index=0):
    if index==len(list):
        return 
    print(list[index])
    print_list(list, index+1)

fruits=["apple","banana", "mango "  , "grapes"  , "orange"]
print_list(fruits)