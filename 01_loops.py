#Chapter 7: loops in python
# While loop
i=0
while(i<10):
   print("Yes" + str(i))
   i=i+1
print("Done!") 
#Print number 1 to  50
i=1
while(i<=50):
    print(i,"\t") 
    i=i+1
i=0
while i<5:
   print("Harry") 
   i=i+1 
#Display content of the list using while loops
fruits=["Banana","Grapes","Watermelon","Mango"]
i=0
while(i<len(fruits)):
    print(fruits[i])
    i=i+1
#For loop
l=[1,7,8]
for item in l:
    print(item) 
fruits=["Banana","Grapes","Watermelon","Mango"]   
for item in fruits:
    print(item)  
#Range function
for i in range(1,8) :# by default range start with 0
    print(i)      
for i in range(0,8,2) :# range(start,stop,step value) step size by default one
    print(i) 
#for loop with else
for i in range(5) :
    print(i) # loop is exhausted(end)then print else   and also use with while loop
else:
    print("This is inside else of for!")    
# Break statement
for i in range(6) :
   print(i) # loop is exhausted(end)then print else   and also use with while loop
   if(i==5):
       break # Exit the loop without successfull termination(hum 10 tk ki value print krna chahte the pr break ki vgah se bech me exit ho gya )
else:# else vala part loop ke successful termination pr he execute hota h
    print("This is inside else of for!")  
#continue statement
for i in range(8) :
   # print(i) # loop is exhausted(end)then print else   and also use with while loop
   if(i==4):
      continue #ye 5 ke leye nhi chalenga or continue if ko break krta h niche jo bhi statement ho vo print nhi hoga
      print(i)   
   #print(i)    
for i in range(10):
    if(i%2!=0):
        continue
    print(i)
# pass statement
i=0
if i>0:
    pass # it does not through an error it is null statement means do nothing
print("outside the  loop")
def run(player):
    pass # we use pass with function and while loop also
#practice set:1 Display table of given number
num=int(input("Enter the number:"))
for i in range(1,11):
    #print(str(num)+ "x" + str(i) + "=" + str (i*num))
    print(f"{num}X{i}={num*i}")# f string for expression we use curly bracket for numerical value 
#2  Given a list display greeting name start with S  
l=["Harry","Sohan","Sachin","Rahul"]  
for name in l:
    if(name.startswith("S")):
        print("Hello " + name )
#3 display a table using while loop
num=int(input("Enter the number:"))       
i=1
while(i<=10) :
    print(str(num) + "x" + str(i) + "=" + str(i*num))
    # print(f"{num}x{i}={i*num}")
    i=i+1
#4 Check given number is prime or not
num=int(input("Enter the number:"))
prime=True
for i in range(2,num) :
    if(num%i==0):
        prime=False
        break
if prime:
    print("The number is prime!")  
else:         
    print("The number is not prime!")    
#5 Display sum of first n  natural number using while loop
num=int(input("Enter the number:"))
sum=0
i=1
while(i<=num):
    sum=sum+i
    i=i+1
print("The sum of number is:",sum)
#6 Calculate factrial using for loop
num=int(input("Enter the number:"))
fact=1
if(num==1):
    print("The factorial of 1 is 1 itself!")
elif(num==0) :
      print("The factorial of 0 is 1 !")
else:
    for i in range(2,num+1):
        fact= fact*i
        # print("The factorial of", num, "is:", fact)
    print(f"The factorial of {num} is : {fact}")
#7 Display pattern
n=int(input("Enter the number:"))
for i in range(n):
    print("*" * (i+1)) 
#8 Display pattern  
n=int(input("Enter the number:"))
for i in range(n) :# rows
    print(" " * (n-i-1) , end="")# space print
    print("*" * (2*i+1))
    #print(" " * (n-i-1))# space print
# Display table in reverse order
num=int(input("Enter the number:"))
for i in range(10,0,-1):
   
    #print(str(num)+ "x" + str(i) + "=" + str (i*num))
        print(f"{num}X{i}={num*i}")
# Display pattern 
n=int(input("Enter a number:"))
for i in range(n):
    for j in range(n):
        if(i==0 or i==n-1 or j==0 or j==n-1 ):
            print("* ",end="")
        else:
            print(" ",end=" ")    
    print(" ")
 


    
     





        


      


 

