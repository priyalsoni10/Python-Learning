# Chapter:6 Conditional expression
# IF ELIF LADDER
a=8
if(a<3):
    print("The value of a is less than 3!")
elif(a>13):
    print("The value of a is greater than 13!")
elif(a>7):   
    print("The value of a is greater than 7!")
else:
    print("The value of a is  not greater than 3,7 and 13 !")          
# Multiple if 
b=14
if(b<3):
    print("The value of b is less than 3!")#it is independent
if(b>13):
    print("The value of b is greater than 13!")# it is independent
if(b>7):   
    print("The value of b is greater than 7!")# it is dependent it is a if-else ladder
else:
    print("The value of b is not greater than 3,7 and 13 !")
#Nested if 
num1=int(input("Enter a number:"))
num2=int(input("Enter a number:"))
num3=int(input("Enter a number:"))
if(num1>num2):
    if(num1>num3):
        print(num1,"is greater!")
    else:
        print(num3,"is greater!")
elif(num2>num1):
    if(num2>num3):
        print(num2,"is greater!")
    else:
        print(num3,"is greater!")    
else:
    print(num3,"is greater!")        
# Display yes if age greater than 18
age=int(input("Enter the age :"))  
if(age>18)  :
    print("Yes it is eligible for vote!")
elif(age<18):
      print("No it is not eligible for vote!")
    #   logical operator
age=int(input("Enter the age :"))  
if(age>10 and age<25)  :
    print("NO you can not work with us !")
elif(age>25 and age<60):    
     print("No you cannot work with us!")
elif(age<10 or age>60):
    print("You are not fit !")
else:
     print("Invalid input!")
# is ,in operator 
a=None
if(a is None):# is is similar to(==)operator but is is used for same object a ( a is none or a=None) 
    print("Yes")
else:# else is optional
    print("No")
l=[45,78,93,29] # in is used for iterating a list or find given  number is present or not
print(39 in l) 
# practice set: 1 find greater of 4 number entered by user
num1=int(input("Enter a number1:"))  
num2=int(input("Enter a number2:"))  
num3=int(input("Enter a number3:"))  
num4=int(input("Enter a number4:"))  
if(num1>=num2 and  num1>=num3 and num1>=num4):
         print(num1,"is greater!")
elif(num2>=num1 and num2>=num3 and num2>=4):
         print(num2,"is greater!")    
elif(num3>=num1 and num3>=num2 and num3>=num4):         
         print(num3,"is greater!")     
else:
     print(num4,"is greater!")  
    # OR
num1=int(input("Enter a number1:"))  
num2=int(input("Enter a number2:"))  
num3=int(input("Enter a number3:"))  
num4=int(input("Enter a number4:"))   
if(num1>num4):
     f1=num1
else:
     f1=num4
if(num2>num3):
     f2=num2
else:
     f2=num3 
if(f1>f2):
      print(str(f1)," is greatest!")   
else:
      print(str(f2)," is greatest!")    
# Display a student pass or fail each student requires 40% marks and 33% mark in each subject 
sub1=int(input("Enter a mark of sub1 :"))      
sub2=int(input("Enter a mark sub2 :"))      
sub3=int(input("Enter a mark of sub3:"))      
if(sub1<33 or sub2<33 or sub3<33):
     print("You are fail because you have less than 33% in one of the subjects!")   
avg= (sub1+sub2+sub3)/3    
print("Your percentge is:",avg) 
if(avg<40):
     print("You are fail due to total percentage less than 40!")  
else:
     print("Congragulation you pass the exam!")
# Dispaly and detect spam if the following keyword in your program
 #"Make a lot of money","Buy now","Subscribe this","Click this"  
text=input("Enter the text: ")   
spam=False 
if("Make a lot of money" in text):
     spam=True      
elif("Buy now" in text):
     spam=True
elif("Subscribe this" in text):
     spam=True
elif("Click this" in text):
     spam=True
else:
     spam=False 
if(spam):
     print("This text is spam!")   
else:
     print("This text is not spam!")   
# Display a name which contain less than 10 character 
name=input("Enter a name: ")
print(len(name))      
if(len(name)<10):
     print("Your name contain less than 10 character:",name)   
else:
     print("Your name contain  greater than 10 character:",name) 
#Find name which is present in a list or not
l=["herry","shubham","rohit","rohan","aditi","shipra"]   
name=input("Enter the name to check:")
if(name  in  l):
     print("Your name is present in the list!")
else:
     print("Your name is not present in the list!")
#Display grade and marks enter by user
marks=int(input("Enter the marks:"))
if(marks>=90):
     grade="Ex"
elif(marks>=80):
     grade="A"     
elif(marks>=70):
     grade="B"     
elif(marks>=60):
     grade="C"
elif(marks>=50):
     grade="D" 
else:     
     grade="F" 
print("Your grade is:" + grade) 
# Display a post talking about "Harry" or not
names=input("Enter a name:") 
Herry=False
name_lower=names.lower()
if name_lower=="herry":
    Herry=True
if Herry:
    print("Post is talking about Herry!" )   
else:
    print("Post is not talking about Herry!" )  
    # OR
names=input("Enter a name:") 
Herry=False
name_capital=names.capitalize()
#print(name_capital)
if name_capital=="Herry":
    Herry=True
if Herry:
    print("Post is talking about Herry!" )   
else:
    print("Post is not talking about Herry!" ) 











    




                    
     




        



