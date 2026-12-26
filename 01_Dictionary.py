#Chapter:5 Dictionary & Sets
mydict={
    "Fast":"In a quick manner",
    "Harry":"A coder",
     "Mark":[1,3,5,8],
     "anotherdict":{"Harry","Player"},
         1  :2
}
print(mydict["Fast"])
print(mydict["Harry"])
mydict["Mark"]=[5,6,8,1]
print(mydict["Mark"])
print(mydict["anotherdict"])
#Dictionary methods
print(mydict.keys())#print the key of dictionary
print(mydict.values())#print the value of dictionary
print(type(mydict.keys()))
print(type(mydict.values()))
print(mydict.items()) #print all key value pairs of dictionary
print(mydict)
updatedict={ "Radhe":"Brother",
            "Harry":"A dancer"} # update the dictionary using update()
mydict.update(updatedict)
print(mydict)
print(mydict.get("Harry"))# Print value associted with Harry
print(mydict["Harry"])#  Print value associted with Harry
# Difference between mydict[]and .get method
print(mydict.get("Harry2"))# .get method key nhi hone pe error through nhi krega or none return kr dega 
# print(mydict["Harry2"])# ye error through krega key nhi hone pr
#Sets in python
a={1,3,6,8,1}# non repeatative element
print(type(a))
print(a)
a={ }# this will create an empty dictionary not an empty sets
print(type(a))
b=set()# create an empty set
print(type(b))
b.add(2)# add an element in a set
b.add(3)
b.add((2,5,8)) #We can add tuple but it is hashable (it cannot be change)
# b.add([4,5,7]) we cannot add list in a set because it is not hashable (list can be change anytime)  
# b.add({4:5}) we cannot add dictionary  in a set because it is not hashable (dictionary can be change anytime) 
# b[0]=5 it does suupport items assignment 
print(b)# set are mutable but wecannot change value in a set or cannot accessed by index
print(len(b))# length of set given number of element in a set 
b.remove(2)# remove element from set 
# b.remove(5) hum isko remove nhi kr skte kyoki ye tuple h  jo ki set ka ek pura element set hota h  
# b.remove(15) through error because 15 is not present in a set 
b.remove((2,5,8))# we cannot remove only one element in a tuple but we remove all element of tuple set in a set 
print(b)
print(b.pop())#it can pop any element(random element) in a set
print(b)
b.clear()# it clear all the element in a set(empty set)
print(b)
a={ 2,7,0,3,6,5}
b={ 2,8,6,3,9,1}
print(a.union(b))
print(b.union(a))
print(a.intersection(b))
print(b.intersection(a))
print(a.difference(b))
print(b.difference(a))
#Practice set 1:Program to create a dictionary of  hindi words translate english entered by user 
mydict={"Pankha":"Fan","Dabba":"Box","Vastu":"Items"}
print("Option are:\n",mydict.keys())
a=input("Enter hindi words:")
# 2 print("The meaning of your words is:",mydict[a])
print("The meaning of your words is:",mydict.get(a))
# 3 Input 8 number by user and display unique number(ones)
num1=int(input("Enter number 1:"))
num2=int(input("Enter number 2:"))
num3=int(input("Enter number 3:"))
num4=int(input("Enter number 4:"))
num5=int(input("Enter number 5:"))
num6=int(input("Enter number 6:"))
num7=int(input("Enter number 7:"))
num8=int(input("Enter number 8:"))
s={num1,num2,num3,num4,num5,num6,num7,num8}
print(s)
# 4 create a set of int 18 and string "18" and print
s={ 18,"18",18.0}# 18.0 considered as 18 it is not unique value
print(s)
s={ 18,"18",18.1}# 18.1 considered as 18 it is is unique value
print(s)
# 4 print length of given set:1 s=set() 2 s.add(20) 3 s.add(20.0) 4 s.add("20")
s=set()
print(len(s))
s.add(20)
print(len(s))
s.add(20.0)
print(len(s))
s.add("20")
print(len(s))
print(s)
# 5 Type of s={}
s={} # it is a dictionary
print(type(s))
# 6 create dictionary and allow 4 friends to enter your favourite language and print thei name using key-values
favLang={}
f1=input("Enter your favrite language Prisha:")
f2=input("Enter your favrite language Priyal:")
f3=input("Enter your favrite language Prachi:")
f4=input("Enter your favrite language Mili:")
f5=input("Enter your favrite language Priyal:")
favLang["Prisha"]=f1
favLang["Priyal"]=f2
favLang["Prachi"]=f3
favLang["Mili"]=f4
# favLang["Priyal"]=f5 pehle (priyal) keys ki value ko update kr dega last (priyal)ki value se 
print(favLang)#key should be unique but value deplicate is allowed
# 6 can you change value inside list in a set s={8,7,12,"Harry",[1,2]}
# s={8,7,12,"Harry",[1,2]}through error because we can assign list in a set because list is not hashable
# s={8,7,12,"Harry",(1,2)}we can assign tuple but we cannot change value of tuple because it is  hashable


 












