# chapter:8 Function and Recursion
marks=[54,78,94,86]
percentage1=((marks[0]+marks[1]+marks[2]+marks[3])/400)*100
marks2=[74,68,98,82]
percentage2=(sum(marks2)/400)*100
print(percentage1,percentage2)
# Function
def percent(marks):
    percentage=((marks[0]+marks[1]+marks[2]+marks[3])/400)*100 # function defination
    return percentage
marks1=[54,78,94,86]
percentage1=percent(marks1)#function call
marks2=[74,68,98,82]
percentage2=percent(marks2)#function call
print(percentage1,percentage2)
# greeting  user
def greet(name):# user define function
    print("Good Day " + name)
name =input("Enter your name:")    
greet(name) # function with argument greet("Herry")
def mysum(num1,num2):
    return num1+num2
#print(f"Sum of {num1} and {num2} is " + sum )
num1=int(input("Enter num1:"))
num2=int(input("Enter num2:"))
#a=mysum(num1,num2)
print(f"Sum of {num1} and {num2} is " ,mysum(num1,num2))
# Default argument
def greet(name="stranger "):
    print("Good Day " + name )
greet("Harry")
greet()
# Recursion 
def factorial_iter(n):
    fact=1
    for i in range(n):
        fact=fact*(i+1)   # it will iterate 1 to n
    return(fact) 
factorial=factorial_iter(5)       
print("Factorial of given number is:",factorial)
# n!=1*2*3*4....*n
# n!=[1*2*3*4....n-1]*n
# n!=n*(n-1)!
#factorial recursion # it is used to directly used mathematical formula
def factorial_recursive(n):
    if n==0 or n==1:
        return 1
    return n*factorial_recursive(n-1)
factorial=factorial_recursive(0)       
print("Factorial of given number is:",factorial)
# practice set: 1 geatest of three number using function
def maximum(num1,num2,num3):
    if(num1>num2):
        if(num1>num3):
            return num1
        else:
             return num3
    else:
      if(num2>num3):
          return num2
      else:
            return num3  
max=maximum(2,7,10)      
# print("The maximum number is :",max)
print("The maximum number is :" + str(max))
# Celcius to fahrenheit
def farh(cel):
    return (cel*(9/5))+32
c=45 
f=farh(c)
print("The fahrenheit temperature is:" + str(f))
# How do you prevent python print() function to print new line at the end
print("Hello" , end=" ")
print("How" , end=" ")
print("are" , end=" ")
print("you"  , end="\n ") 
print("Priyal", end=" ")
# write a recursive function to calculate sum of first n natural number
# sum(n)=sum(n-1)+n
def sum_recursive(n):
    if(n==1):
        return 1
    else:
        return n+sum_recursive(n-1)
n=int(input("\nEnter a number:"))
Sum=sum_recursive(n)
print("Sum of first n natural number is:" + str(Sum))
# Display pattern
n1=int(input("Enter a number:"))
for i in range(n1):
    print("* " * (3*0+n1-i))# n-i to print reverse
# Write  a python function to remove a given word from a string and strip if at the same time 
this="    Herry is good     "
print(this)
print(this.strip())
def remove_and_split(string,word):
    newStr=string.replace(word," ")
    return newStr.strip()
this= "    Herry is  a good     "
n=remove_and_split(this ,"a")
print(n)
# display table of given number using while loop
def multiplication(n):
    i=1
    while(i<=10):
        print(f"{n}x{i}={n*i}")
        i=i+1
n= int(input("Enter a number:"))
multiplication(n)  
# using for loop
def mul_Table(number):
    for i in range(1,11):
        print(f"{n}x{i}={n*i}")
number= int(input("Enter a number:"))
multiplication(number)          

    


       
       