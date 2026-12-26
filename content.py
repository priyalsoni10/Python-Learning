# replace word
with open("sample1.txt",'rt')as f:
         content=f.read()
content=content.replace("donkey","s%^@s^%") 
with open("sample1.txt",'w')as f:
         f.write(content)  
# replace list               
words=["Donkey","Kaddu","Motu","Buddhu"]
with open("sample1.txt",'rt')as f:
         content=f.read()
for word in words:         
        content=content.replace(word,"s%^@s^%") 
with open("sample1.txt",'w')as f:
         f.write(content)  
# read and find with open("log.txt")as f:
with open("log.txt")as f:
    content= f.read()
if 'python' in content.lower():
     print("Yes python is present!")
else:
     print("No python is not present!")     
# copy of file
with open ("hiscore.txt",'rt') as f:
     content=f.read()
with open("copy.txt",'w') as f:
     f.write(content)
# program are identical or not (content matches on other file)
# file1='copy.txt'
file1='log.txt'
file2='hiscore.txt'
with open(file1) as f:
    f1=f.read()
with open(file2) as f:
    f2=f.read() 
if f1==f2 : 
    print("Files are identical!") 
else:                
    print("Files are not identical!")       
# Program to wipe out content of a file
File="sample1.txt"
with open(File,"w")as f:
     f.write("")
# rename of file     
# import os     
# oldname="sample2.txt"
# newname="renamed_by_python.txt"
# with open(oldname,'rt') as f:
#      content1=f.read()
# with open(newname,"w") as file:
#      f.write(content1)         
# os.remove(oldname)      
 
 
# Static meythod
class Employee:
    company="Google"
    def getSalary(self,signature):# self nhi lekhege to error throw krega
        # print("Salary is  100K")
    
        print(f"Salary of employee who working {self.company} in {self.salary} \n {signature}")
#  static method   
    @staticmethod   
    def greet():#static method me self error throw krega 
        print("Good morning Sir")
harry=Employee()
harry.salary=100000
harry.getSalary("Thanks!")#internaly ye isme( Employee.getSalary(harry)) convert hojaata h or self nhi lgane pr one positional argument error dega 
# Employee.getSalary(harry)
harry.greet()# static method automatecally issme convert krdege Employee.greet(harry)

