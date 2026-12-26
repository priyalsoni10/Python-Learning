# @staticmethod & @classmethod also a property decorater
class Employee:
    company="Bharat-Gas"
    salary=5600
    salarybonus=500
    # totalSalary=6100 ye hard h agar hmara bonus ya salary kuch change hota h to humme iss bhi change krna pdega
    @property # getter method
    def totalSalary(self):
        return self.salary+self.salarybonus
    @totalSalary.setter   #setter method
    def totalSalary(self,val):
        self.salarybonus=val-self.salary

e=Employee()  
# e.totalSalary() ye error dega property decorater ki vagah se    
# property decorater ak aisa function h jo internally function ko call krke value generaye krega  
print(e.totalSalary)
e.totalSalary=5800
print(e.salarybonus)
print(e.salary)
# Operator overloading
class Number:
    def __init__(self,num) :# Dunder method
        self.num=num
    def __add__(self,num2):# operater overload
        print("Let's add ")   
        # return 300 always return 300
        return self.num+num2.num # return sum of value
    def __mul__(self,num2):# operater overloading
        print("Let's multiply ")   
        # return 300 always return 300
        return self.num*num2.num # return multiplication of value
n1=Number(4) # hmne ek class(custom datatype) bnai h uska object n1 h jiski value 4 h but ye add nhi hoga ye         
n2=Number(6) # hmne ek class(custom datatype) bnai h uska object n2 h jiski value 6 h but ye add nhi hoga ye          
# n1+n2    #let's add print hoga   
sum=n1+n2 # n1+n2 call hone pr add method call hoga let's add  bhi print hoga
mul=n1*n2 # n1*n2 call hone pr mul method call hoga  let's multiply bhi print hoga
# print(sum)# always return 300
print(sum) #10
print(mul) # 24
# divide overload method=__truediv__, floor method overload=__floordiv__, sub=__sub__
# Other dunder method in python
class Employee:
    company="Bharat-Gas"
    salary=5600
    salarybonus=500
    # totalSalary=6100 ye hard h agar hmara bonus ya salary kuch change hota h to humme iss bhi change krna pdega
    @property # getter method
    def totalSalary(self):
        return self.salary+self.salarybonus
    @totalSalary.setter   #setter method
    def totalSalary(self,val):
        self.salarybonus=val-self.salary

e=Employee()  
# e.totalSalary() ye error dega property decorater ki vagah se    
# property decorater ak aisa function h jo internally function ko call krke value generaye krega  
print(e.totalSalary)
e.totalSalary=5800
print(e.salarybonus)
print(e.salary)
# Operator overloading
class Number:
    def __init__(self,num) :# Dunder method
        self.num=num
    def __add__(self,num2):# operater overload
        print("Let's add ")   
        # return 300 always return 300
        return self.num+num2.num # return sum of value
    def __mul__(self,num2):# operater overloading
        print("Let's multiply ")   
        # return 300 always return 300
        return self.num*num2.num
    def __str__(self) :
        return f"Decimal Number:{self.num}"
    def __len__(self):
        return 1        
n= Number(9)    
print(n)
print(len(n))
# Practice set:1 Create a class c2dvector and use to create another class represent 3-d vector
class C2dvector:
    def __init__(self,i,j) :
        self.icap=i
        self.jcap=j
    def __str__(self) :
        return f"{self.icap}i + {self.jcap}j" 
class C3dvector(C2dvector):
    def __init__(self,i,j,k) :
        super().__init__(i,j)
        self.kcap=k
    def __str__(self) :
        return f"{self.icap}i + {self.jcap}j + {self.kcap}k" 

v2dvector=C2dvector(1,3)
v3dvector=C3dvector(1,9,7)
print(v2dvector)       
print(v3dvector)       
#2 create calss pets from class animal and futher create class dog from pets add method bark to class Dog  
class Animals:
    animalType="Mammal"
class Pets:
    color="White"
class Dog:
    @staticmethod # bark method apne kisi bhi class or instance attribute ko use nhi krega
    def bark() :       
       print("Bow bow !")
d=Dog()
a=Animals()
p=Pets()
d.bark()   
print(a.animalType)    
print(p.color)  
#3 create class Employee and add salary and increment properties to it using setter method show salary after increment
# salaryAfterIncrement=salary*increment
class Employee:
    salary= 1000
    increment=1.5
    @property
    def salaryAfterIncrement(self):
        return self.salary*self.increment
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self,sai):
        self.increment=sai/self.salary
e=Employee()
print(e.salaryAfterIncrement)    
e.salaryAfterIncrement=2000
print(e.increment)      
#4 Write class complex to represent complex number along with overload operator(+,*) which add and multiply them
# (a+bi)(c+di)=(ac-bd)+(ad+bc)i
class Complex:
    def __init__(self,r,i):
        self.real=r
        self.imaginary=i
    def __add__(self,c):
        return Complex(self.real+c.real,self.imaginary+c.imaginary)
    def __mul__(self,c):
        mulReal=self.real*c.real - self.imaginary*c.imaginary
        mulImg=self.real*c.imaginary+self.imaginary*c.real
        return Complex(mulReal,mulImg)
    def __str__(self):
        if self.imaginary<0:
            return f"Complex number :{self.real}-{-self.imaginary}i" 
        else:
            return f"Complex number :{self.real}+{self.imaginary}i"     
c1=Complex(1,-4)
c2=Complex(331,-37)  
print(c1 + c2)      
print(c1 * c2)  
#5 create class vector of n dimension  and overload  +(sum ) and *(dot product) operator
class Vector:
    def __init__(self,vec):
        self.vec=vec
    def __str__(self):
        str1=""
        index=0
        for i in self.vec:
            str1 += f" {i}a{index} +"
            index +=1
        return str1[:-1]  
    def __add__(self,vec2):
        newList=[]
        for i in range(len(self.vec)) :
            newList.append(self.vec[i] + vec2.vec[i]) 
        return Vector(newList)
    def __mul__(self,vec2):
        sum=0
        for i in range(len(self.vec)) :
            sum += self.vec[i] * vec2.vec[i]
        return  sum    
v1=Vector([1,4,6]) 
v2=Vector([1,6,9])
print(v1+v2) # vector quantity
print(v1*v2)    # scalar quantity  
#6 Create a vector 7icap+8jcap+10kcap assume vector dimension is 3
class Vector:
    def __init__(self,vec):
        self.vec=vec
    def __str__(self):
        return f"{self.vec[0]}i + {self.vec[1]}j + {self.vec[2]}k"  
v1=Vector([7,8,10])    
v2=Vector([1,6,9])    
print(v1)
print(v2)
# override __len__() method on vector of 5 to display dimension of vector
class Vector:
    def __init__(self,vec):
        self.vec=vec
    def __str__(self):
        str1=""
        index=0
        for i in self.vec:
            str1 += f" {i}a{index} +"
            index +=1
        return str1[:-1]  
    
    def __add__(self,vec2):
        if len(self.vec)!=len(vec2.vec):
            print("Length of vector is not Equal")
        else:    
            newList=[]
            for i in range(len(self.vec)) :
                newList.append(self.vec[i] + vec2.vec[i]) 
            return Vector(newList)
    def __mul__(self,vec2):
        sum=0
        if len(self.vec)!=len(vec2.vec):
            print("Length of vector is not Equal")
        else:    
            for i in range(len(self.vec)) :
                sum += self.vec[i] * vec2.vec[i]
            return  sum 
    def __len__(self) :
        return len(self.vec)  
v1=Vector([1,4,-6,8]) 
v2=Vector([1,6,7,-4])
print(v1+v2) # vector quantity
print(v1*v2)    # scalar quantity  
print(len(v1))
print(len(v2))