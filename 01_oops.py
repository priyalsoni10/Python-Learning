# chapter:10 OOPS in Python
# Dry principle : do not reapeat youeself also  function use this principle 
a=12
b=13# procedural programming
print(f"The sum of a+b is:{a+b} ")
class Number :# class memory nhi leta h 
    def sum(self):
        return self.a + self.b
num=Number()# object instantiation   
num.a=12
num.b=34
s=num.sum() 
print(s)
''' Pascal Case :EmployeeName  # First or second  and so on word is always capital letter
camel Case:isNumeric , isFloat # First letter is always small & other word is capital     '''
import pandas as pd
pd.DataFrame()

class RailwayForm:
    formtype="RailwayForm"
    def printData(self):
        print(f"Name is {self.name}")
        print(f"Train is {self.train}")
harryApplication=RailwayForm()    
harryApplication.name="Harry"
harryApplication.train="Rajdhani Express"
harryApplication.printData()
# game
# class Remote:
#     pass
# class Player:
#     def moveRight(self):
#         pass
#     def moveLeft(self):
#          pass
#     def moveLeft(self):
#         pass
# player1=Player()# object instantiation means memory allocation  
# remote1=Remote() 
# if(remote1.isLeftpressed()):
#     player1.moveLeft()
# Class Attribute
class Employee:
    company="Google"# class attribute
    salary =100
harry=Employee()
rajni=Employee()
# create instance attribute for both object
# harry.salary=300 # instance attribute (harry object and salary attribute)
rajni.salary=400 # phle vo instance attribute find krega nhi mila to class attribute find krega 
print(harry.company)    
print(rajni.company) 
Employee.company="Youtube" # class attribute change 
print(harry.company)    
print(rajni.company) 
print(harry.salary) 
print(rajni.salary) 
# print(rajni.address) ye error throw krega kyoke instace or class dono me address attribute nhi h
# self # Self ek aisa parameter jo automatically pass hota h object ko call krne pr 
class Employee:
    company="Google"
    def getSalary(self):# self nhi lekhege to error throw krega
        print("Salary is  100K")
        print(f"Salary of employee who working {self.company} in {self.salary}")
harry=Employee()
harry.salary=100000
harry.getSalary()#internaly ye isme( Employee.getSalary(harry)) convert hojaata h or self nhi lgane pr one positional argument error dega 
Employee.getSalary(harry) #or self nhi lgane pr one positional argument error dega get salary argument nhi leta h 
# Static meythod
class Employee:
    company="Google"
    def getSalary(self,signature):# self nhi lekhege to error throw krega
        # print("Salary is  100K")
    
        print(f"Salary of employee who working {self.company} in {self.salary}\n{signature}")
#  static method   
    @staticmethod   
    def greet():#static method me self error throw krega 
        print("Good morning Sir")
    @staticmethod
    def time():
        print("The time is 9 am in the morning")    
harry=Employee()
harry.salary=100000
harry.getSalary("Thanks!")#internaly ye isme( Employee.getSalary(harry)) convert hojaata h or self nhi lgane pr one positional argument error dega 
# Employee.getSalary(harry)
harry.greet()# static method automatecally issme convert krdege Employee.greet(harry)
harry.time()
# Constructor
class Employee:
    company="Google"
    def __init__(self,name,salary,subunit) :# constructor
        self.name=name
        self.salary=salary
        self.subunit=subunit
        print("Constructor is created!")
    def getDetails(self):
        print(f"The name of employee is:{self.name}")    
        print(f"The salary of employee is:{self.salary}")    
        print(f"The subunit of employee is:{self.subunit}")    
    def getSalary(self,signature):# self nhi lekhege to error throw krega
        # print("Salary is  100K")
    
        print(f"Salary of employee who working {self.company} in {self.salary}\n{signature}")
#  static method   
    @staticmethod   
    def greet():#static method me self error throw krega 
        print("Good morning Sir")
    @staticmethod
    def time():
        print("The time is 9 am in the morning")    
harry=Employee("Harry",10000,"Youtube")#object can be instantiated using constructor
# harry=Employee()throw an error three positional argument
harry.getDetails()
# harry.salary=100000
# harry.getSalary("Thanks!")#internaly ye isme( Employee.getSalary(harry)) convert hojaata h or self nhi lgane pr one positional argument error dega 
# # Employee.getSalary(harry)
# harry.greet()# static method automatecally issme convert krdege Employee.greet(harry)
# harry.time()
# Practice set:1 Create programmer storing information working at microsoft
class Programmer:
    company="Microsoft"
    def __init__(self,name,product):
        self.name=name
        self.product=product
    def getInfo(self):
        print(f"The name of  {self.company}  programmer is {self.name} and the product is {self.product}")
harry=Programmer("Harry","Skype")
alka=Programmer("Alka","Github")
harry.getInfo()
alka.getInfo()
# Program to make calculater capable of find square, cube and square root
class Calculater:
    def __init__(self,num):
        self.number=num 
    def square(self):
        print(f"The value of {self.number} square is {self.number**2}")
    def squareRoot(self): 
        print(f"The value of {self.number} square is {self.number**0.5}")   
    def cube(self): 
        print(f"The value of {self.number} square is {self.number**3}")  
a=Calculater(4)
a.square()
a.squareRoot()
a.cube()
# create a clss with a class attribute a; create an object from it and set a directly using object.a =o Does this change the class atrribute 
class Sample:
    a="Harry" # class attribute(a)
obj=Sample()
obj.a="Vikky" # instance attribute(a) instance attribute nya create hoga class attribute change nhi hoga
# Sample.a="Vikky"# ye class attribute change krdega
print(Sample.a)  # output Harry  
print(obj.a) # Vikky  
# print(Sample.a)
# Greet the user using static method
class Greet:
    @staticmethod
    def greet():
        print("Good morning Sir \n welcome to the programming world!")
harry=Greet()
harry.greet()
#program to fair information of train(ticket booking,no of seat available) 
class Train:
    def __init__(self,name,fare,seats):
        self.name=name
        self.fare=fare
        self.seats=seats
        self.available_seat=seats
        self.seat_status=[False]*seats
    def getStatus(self) :
        print(f"The name of train is {self.name}")   
        print(f"The seats  available in this train are: {self.available_seat}") 
        print(f"Seat status {["Booked" if status else "Available"
                              for status in self.seat_status]}")
    def fareInfo(self):
        print(f"The price of ticket is: Rs {self.fare}") 
    def bookTicket(self):
        if(self.available_seat>0):
            for i in range(self.seats):
                     if not self.seat_status[i]:
                        self.seat_status[i] = True
                        self.available_seat-=1 
                        print(f"Your ticket has been booked and your seat number is {i + 1}")
                        break
        else:
            print("Sorry! This train is full kindly try in tatkal") 
    def cancelTicket(self,seatNo):
        if seatNo<=0 or seatNo>self.seats:
            print("Invalid seat number!")
            return
        if self.seat_status[seatNo-1]:
            self.seat_status[seatNo-1]=False
            self.available_seat+=1
            print(f"Your Ticket for seat number {seatNo} has been canceled!  ")
        #   print(f"The  available seat no is:{seatNo}")
            
        else:
            print(f" Seats are already available {seatNo},you can't cancel a non existing booking")

      
intercity=Train("Intercity Express: 14015",90,5)
# intercity=Train("Intercity Express: 14015",90,2)
intercity.getStatus()
intercity.fareInfo()
intercity.bookTicket()
intercity.bookTicket()
# intercity.bookTicket()
# intercity.bookTicket()
intercity.getStatus()
intercity.cancelTicket(1)
intercity.bookTicket()
intercity.bookTicket()
intercity.getStatus()
# Can you change the self parameter inside address to something else try and see the effect
class Sample:
    # def __init__(self,name):# self ki jagah kuch bhe likhegee to bhe work krega
    def __init__(harry,name):
        # self.name=name
        harry.name=name
obj=Sample("Harry")
print(obj.name)



