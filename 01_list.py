# Chapter:4 List and Tuples
# Create a list using []
a=[3,5,7,5]
# Print the list using print function
print(a)
# Access using index like a[0],a[1],a[2],a[3]
print(a[1])
# Change the value of list using  a[index]=value
a[3]=9
print(a)
# we can create a item with different datatypes
a=[1,True , "ABC",5.7]
print(a)
# list slicing
friends=["Harry","Tom","Rohan","Sam","Divya",45]
print(friends[0:4])
print(friends[-4:])
print(friends[:-1:2])
print(friends[0::2])# jha se start hua vo bhi print hoga
print(friends[::-1])# jha se start hua vo bhi print hoga
print(friends[::-2])# jha se start hua vo bhi print hoga
print(friends[::-3])# jha se start hua vo bhi print hoga
print(friends[0::3])# jha se start hua vo bhi print hoga
# list method 
l1=[1,8,7,2,21,15]
# l1_sorted=l1.sort()#aisa krne pr none return krega kyuki yha actual list change horrhi h na ki l1_sorted me store nhi horrhi h
# print(l1_sorted)
l1.sort()
print(l1)
l1.reverse()
print(l1)
l1.append(8)# add at end of list
print(l1)
l1.insert(3,8)# l1.insert(index,value)
print(l1)
l1.pop()# delete last element in the list 
print(l1)
l1.remove(21)# remove any element that we pass in the function
print(l1)
# Creating a tuples using ()
t=(1,2,3,4,5)
# printing the elements of tuples
print(t[1])
# We cannot update the value of tuple
# t[0]=10 # give error
t1=()# create empty tuple
print(t1)
# t2=(1)# wrong way to declare tuple with single element
t2=(1,)# Right way to declare tuple with single element
print(t2)
#tuple method
t1=(1,2,4,6,8,3,4,2,7,9,4)
print(t1.count(4))# occurance of 4 in tuples
print(t1.index(3))# give index of element
# practice set:1.Print list of 7 fruit entered by user
f1=input("Enter fruit number 1 :")#use Alt+mouse click for multiple cursor
f2=input("Enter fruit number 2 :")#use Alt+shift+mouse click for multiple cursor
f3=input("Enter fruit number 3 :")
f4=input("Enter fruit number 4 :")
f5=input("Enter fruit number 5 :")
f6=input("Enter fruit number 6 :")
f7=input("Enter fruit number 7 :")
myFruitList=[f1,f2,f3,f4,f5,f6,f7]# ctrl+Enter for new line
print(myFruitList)
# 2.Display student mark in sorted manner mark entered by user 
m1=int(input("Enter Mark of Student 1 :"))#use Alt+mouse click for multiple cursor
m2=int(input("Enter Mark of Student 2 :"))#use Alt+shift+mouse click for multiple cursor
m3=int(input("Enter Mark of Student 3 :"))
m4=int(input("Enter Mark of Student 4 :"))
m5=int(input("Enter Mark of Student 5 :"))
m6=int(input("Enter Mark of Student 6 :"))
myList=[m1,m2,m3,m4,m5,m6]
myList.sort()
print(myList)
# check tuple cannot change in python
'''t=(1,3,5,8,8,9)
t[3]=6
print(t)'''
# Sum of list of 4 number
l=[3,6,8,9]
print(l[0]+l[1]+l[2]+l[3])
print(sum(l))
# Count number of zeos in tuple
t1=(0,8,7,6,0,5,6,4,0,3,0)
print(t1.count(0))







