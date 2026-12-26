#Chapter:2 Variables and datatypes
a="ABC" # string literal  double quotes me new line include nhi kr skte 
b=345
c=45.32
d='''ABC'''
e='"ABC"'
f="'ABC'"
g=(7>3)
h=None  #undefine things(kuch nhi) ko dekhane ke leye
_i=27
j_22=54.5
# printing variable
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(g)
print(h)
print(_i)
print(j_22)
#print type of variable
print(type(g))
print(type(a))
# Rules
'''variables can contain alphabet,digits,and underscore and variable can only start with alphabet and underscore and 
it cannot start with digit and also @ symbol 
no while space is allowed to be used to inside a variable name '''
#operator in python 
# Arithmetic operator(+,-,*,/,%)
#Assignment operator(=,+=,-=,*=,/+)
#Comparision operator(>=,<=,<,>,!=,==)
#Logical operator(and,or,not)
a=3
b=4
a+=2
b-=2
b*=2
a/=2
c=(4>1)
d=(8<=9)
e=(6>2)
f=(6>=10)
g=(9==0)
h=(9!=3)
a=True
b=False

print("The value of 3+4 is: ",3+4)
print("The value of 3-4 is: ",3-4)
print("The value of 3*4 is: ",3*4)
print("The value of 3/4 is: ",3/4)
print("The value of 3%4 is: ",3%4)
print("The value of a+= is: ",a)
print("The value of b-= is: ",b)
print("The value of a*= is: ",a)
print("The value of b/= is: ",b)
print("The value of (4>1) is: ",c)
print("The value of (8<=9) is: ",d)
print("The value of (6>2)  is: ",e)
print("The value of(6>=10)  is: ",f)
print("The value of (9==0) is: ",g)
print("The value of (9!=3)is: ",h)
print("The value of (a and b) is: ",a and b)
print("The value of (a or b) is: ",a or b)
print("The value of ( not a ) is: ",not a )
# typecasting
a="3534"
b="34.2"
c=45.7
d=34.5
print(type(a))
a=int(a)
print(a+5)
print(type(b))
b=float(b)
print(b)
print(type(c))
c=str(c)
print(c)
d=int(d)
print(d)
# input function
a=input("Enter a  value :") # all input takens as strings
a=int(a)# convert a to integer if possible
print(type(a))
b=eval(input("Enter something:"))# USED TO GIVE EXPRESSION IN STRING FORM
print(type(b))
#Practice set:1. Add two numbers
a=34
b=46
print("The value of a and b is:",a+b)
# Find remainder of number 
a=80
b=20
print("The value  of a%b is:",a%b)
#check datatype of variable using input function
c=input("Enter the string:")
print(type(c))
# using comparision operator to check a is greater than b take a=34,b=80
a=34
b=80
c=(a>b)
print(c)
#Average of two number give by user
a=int(input("Enter a number:"))
b=int(input("Enter second number: "))
print("Average of two number is:",(a+b)/2)
# Square of given number
a=(input("Enter a number:"))
a=int(a)
square=a*a
print("The square of given number is :",square)


