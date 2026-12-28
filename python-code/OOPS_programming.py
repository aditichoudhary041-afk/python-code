class student:
    def __init__(self,name):
        self.name=name

s1=student("aman")
print(s1.name)      
del s1.name
print(s1.name)

class account:
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass

acc1=account("1234","abcd")

print(acc1.acc_no)
print(acc1 .__acc_pass)


class car:
    colour="black"
    @staticmethod
    def start():
        print("car started:")

    @staticmethod
    def stop():
        print("car stop:")

class toyotacar(car):
    def __init__(self,name):
        self.name=name

car1= toyotacar("fortuner")
car2=toyotacar("swift")
print(car1.colour)
car1.stop()
print(car1.name)

#multiple level inheritance
class A:
    vara="welcome to class a"

class B:
    varb="welcome to class b"

class C(A,B):
    varc="welcome to class c"

c1=C()
print(c1.varc)
print(c1.vara)
print(c1.varb)
               
class student:
    def __init__(self, phy , chem , maths):
          self.phy=phy
          self.chem=chem
          self.maths=maths
          self.percentage=str((self.phy + self.chem + self.maths)/3)+"%"

    def calculatepercentage(self):
        self.percentage=str((self.phy + self.chem + self.maths)/3)+"%"

stu1=student(98,97,99)
print(stu1.percentage)

stu1.phy=45
print(stu1.phy)
stu1.calculatepercentage()
print(stu1.percentage)


#property method:
class student:
    def __init__(self, phy , chem , maths):
          self.phy=phy
          self.chem=chem
          self.maths=maths
        #   self.percentage=str((self.phy + self.chem + self.maths)/3)+"%"

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.maths)/3)+"%"
    
stu1=student(98,97,99)
print(stu1.percentage)

stu1.phy=45
print(stu1.phy)
print(stu1.percentage)


#create a complex class
class complex:
    def __init__(self, real , imagine):
        self.real=real
        self.imagine=imagine

    def showNumbers(self):
          print(self.real,"i+",self.imagine ,"j")

    def add(self,num2):
        newReal=self.real+ num2.real
        newImg=self.imagine+num2.imagine
        return complex(newReal,newImg)      

num1=complex(1,3)
num1.showNumbers()

num2=complex(4,5)
num2.showNumbers()

num3=num1.add(num2)
num3.showNumbers()

class circle:
     def __init__(self,raidus):
         self.raidus=raidus

     def area(self):
         return (22/7)*self.raidus**2
     def perimeter(self):
         return 2*(22/7)*self.raidus

c1=circle(21)
print(c1.area())
print(c1.perimeter())

c2=circle(34)
print(c2.area())
print(c2.perimeter())

#define a class with attributes role,department &salary .the class show details ()method

class employe:
    def __init__(self,role,departement,salary):
        self.role=role
        self.department=departement
        self.salary=salary

    def showdetails(self):
        print("role=" ,self.role)
        print("department=",self.department)
        print("salary=",self.salary)

e1=employe("assitant teacher","bca","50,000")    
e1.showdetails() 


#create an engineer class that inherits property from employee & has additional attributes : name & age 
class employe:
    def __init__(self,role,departement,salary):
        self.role=role
        self.department=departement
        self.salary=salary

    def showdetails(self):
        print("role=" ,self.role)
        print("department=",self.department)
        print("salary=",self.salary)

class engineer(employe):
    def __init__(self,  name , age):
        self.name=name
        self.age=age
        super().__init__("softwareengineer", "microsoft" , "80,000")

engg1=engineer("aditi","19")
engg1.showdetails()                     


#create a class mmethod oder  which store item &set use bunder function __get() to convey that: oder 1>oder if price of oder 1>price of oder 2
class oder:
    def __init__(self,item, price):
        self.item=item
        self.price=price

    def __gt__(self, oder2):
        return self.price>oder2.price

oder1=oder("chips",100)
oder2=oder("coke",75)

print(oder1>oder2)
