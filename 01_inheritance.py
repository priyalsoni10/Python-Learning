# Chapter:11 Inheritance and more concept on oops
# loop achieved and used dry principle
class Employee:# base(Parent) class
    company="Google"
    def showDetails(self):
        print("This is an employee!")
class Programmer(Employee):#derived(child)class
    language="Python" 
    company="Youtube"
    def getLanguage(self):
        print(f"The language is {self.language}")
    def showDetails(self):
        print("This is an programmer!")
e=Employee()#object 
e.showDetails() #this is an employee aaega
p=Programmer() 
#Class alg ho or function (method) same ho to function over ridding hota h  
p.showDetails()  #this is an employee aaega but same function dono me ho to vo apni class ka print krega 
print(e.company)  #Google print hoga
print(p.company)  #Google print hoga but company apni class me bhi ho to vo apni class ka print krega
# print(e.language) ye error deha kyoki  parent se child  ki information nhi de skte h  
print(p.language)
# e.getLanguage()ye bhi error dega kyoki parent se child  ki information nhi de skte h
p.getLanguage()
# single inheritance occur when child class inherit only a single parent class
class Employee:# base(Parent) class
    company="Google"
    def showDetails(self):
        print("This is an employee!")
class Programmer(Employee):#derived(child)class
    language="Python" 
    company="Youtube"
    def getLanguage(self):
        print(f"The language is {self.language}")
    def showDetails(self):
        print("This is an programmer!")
e=Employee()#object 
e.showDetails() #this is an employee aaega
p=Programmer() 
# Multiple inheritance occur when the child class inherit from more than one parent
class Employee:# parent class 1
    company="Visa"
    eCode=120
class Freelancer:#parent class 2
    company="Fivver"
    level= 0
    def upgradeLevel(self):
        self.level=self.level+1
class Programmer(Employee,Freelancer):# child class 
# class Programmer(Freelancer,Employee):# child class 
    name="Rohit"
p=Programmer()
p.upgradeLevel()# object se only method call hota h
print(p.level)
print(p.company)#visa isleye print hoga kyoki employee programmer class me phle deya h issleye uske method or properties ko priority melege
# print(p.company) # Fivver
# Multilevel inheritance occur when a child class becomes a parent for another child class
class Person:# parent class for employee class 
    country="India"
    def takeBreath(self):
        print("I am breathing...")
class Employee(Person):# parent class for programmer class
    company="Honda"
    def getSalary(self):
        print(f"Salary is {self.salary}")        
    def takeBreath(self):
         print("I am an employee so I am breathing also...")
class Programmer(Employee):
    company="Fiverr"     
    def getSalary(self):
        print("No salary to programmer!")
    def takeBreath(self):
        print("I am an programmer so I am breathing too...")    
p=Person()
p.takeBreath() # i am breathing
e=Employee()
e.takeBreath() # i a an employee so i am breathing also
pg=Programmer() 
pg.takeBreath() # i a an employee so i am breathing too phle apna function me check krege fir parent me
print(e.company) # Honda
print(pg.company) # Fiverr
print(pg.country)#India
print(e.country)#India
# super method is used to access the method of a super class in the derived class
# super().__init__() for parent constructer call
class Person:# parent class for employee class 
    country="India"
    def __init__(self) :
        print("Initializing Person...\n")
    def takeBreath(self):
        print("I am breathing...")
class Employee(Person):# parent class for programmer class
    company="Honda"
    def __init__(self) :
        super().__init__()
        print("Initializing Employee...\n")
    def getSalary(self):
        print(f"Salary is {self.salary}")        
    def takeBreath(self):
        super().takeBreath()# call super(parent) class same method
        print("I am an employee so I am breathing also...")
class Programmer(Employee):
    company="Fiverr"  
    def __init__(self) :
        super().__init__()# isko hum nhi lgayege to only initializing programmer print hoga
        print("Initializing Programmer...\n")   
    def getSalary(self):
        print("No salary to programmer!")
    def takeBreath(self):
        super().takeBreath()
        print("I am an programmer so I am breathing too...")    
p=Person()
p.takeBreath()# i am breathing
e=Employee()# Initializing Person/Employee dono  print honge (super.()__init__()) ki vagah se ye bhi parent constructor ko call krta h
e.takeBreath()# i am an emploiyee so i am breathing also
pg=Programmer()        
pg.takeBreath()#i am an emploiyee so i am breathing also or I am an programmer so I am breathing too 
# dono run hue kyoki phle usne superclass(parent)ko run kiya fir khud ko
# Constructor super().__init__() for parent constructor call
class Person:# parent class for employee class 
    country="India"
    def __init__(self) :
        print("Initializing Person...\n")
    def takeBreath(self):
        print("I am breathing...")
class Employee(Person):# parent class for programmer class
    company="Honda"
    def __init__(self) :
        super().__init__()
        print("Initializing Employee...\n")
    def getSalary(self):
        print(f"Salary is {self.salary}")        
    def takeBreath(self):
        super().takeBreath()# call super(parent) class same method
        print("I am an employee so I am breathing also...")
class Programmer(Employee):
    company="Fiverr"  
    def __init__(self) :
        super().__init__()# isko hum nhi lgayege to only initializing programmer print hoga
        print("Initializing Programmer...\n")   
    def getSalary(self):
        print("No salary to programmer!")
    def takeBreath(self):
        super().takeBreath()
        print("I am an programmer so I am breathing too...")    
#p=Person()
#p.takeBreath()# i am breathing
e=Employee()# Initializing Person/Employee dono  print honge (super.()__init__()) ki vagah se ye bhi parent constructor ko call krta h
#e.takeBreath()# i am an emploiyee so i am breathing also
pg=Programmer()        
# pg.takeBreath()#i am an emploiyee so i am breathing also or I am an programmer so I am breathing too 
# dono run hue kyoki phle usne superclass(parent)ko run kiya fir khud ko
#class method is a method which is bound to the class and not the object of the class 
# @classmethod decorator is used to create a class
class Employee:
    company="Camel"#class attribute
    salary=100
    location="Delhi"
    def changeSalary(self,sal):# doesnot change class attribute it create new instance attribute
        self.salary=sal# self instance attribute ke leye use hota
    #def changeSalary(self,sal):# change class attribute salary without adding instance attribute
        # self.__class__.salary=sal # Dunder class 
    @classmethod# decorater ek function input leta h or usko modify krta h    
    def changeSalary(cls,sal):# change class attribute salary without adding instance attribute
        cls.salary=sal # cls means class short name   
e=Employee()# object    
print(e.salary)# 100
e.changeSalary(500)
print(e.salary)#500
print(Employee.salary)#100 ,classmethod ki vagah se ye (500)print hoga
