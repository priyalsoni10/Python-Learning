# chapter: 9 File Input/ Output
# use open function to read  the content of the  file
f=open('sample.txt','r')
# f=open('sample.txt')# by default the mode r
# data=f.read()
data=f.read(5)# read only first 5 character
print(data)
f.close()# close the file after work done
# readline function
f=open('sample.txt','rt')# by default r ke sath t lg jaata h tect file me 
# read first line
data=f.readline()
print(data)
# read second line
data=f.readline()
print(data)
# read third line
data=f.readline()
print(data)
# read fourth line ...and so on...
data=f.readline()
print(data)
#reading(r),writing(w),appending(a),updating(+) ,binarymode(rb),textmode(rt)
# Write mode
# f=open('sample.txt','w') remove existing content and overwrite new content in the file 
f=open('sample1.txt','w')# create new file if not exist
data=f.write("I am writing content to the file")
data=f.write("\nThis is nice")# we can call write function multiple time before close
data=f.write("\nHave fun ")
f.close()
# Append mode
f=open('sample.txt','a')# jitne baar hum run krege utni bar append ho jaega
data=f.write("\nAnd it is also a platform independent")# it take string 
f.close()
# with statement(context manager)
with open ('sample1.txt','r') as f:# it close the file automatically 
    a=f.read()
    print(a)
# Practices set:1 Program to read given file poem.txt and find out the word'Twinkle'
with open('poems.txt','r') as f:
    a=f.read()
    if 'Twinkle' in a:
        print("Twinkle is present!")
    else:    
        print("Twinkle is not present!")
# 2 let user play a game and read a given file hiscore if your score is greater than existing hiscore then you update the score           
def game():
    return 120
score=game()
with open('hiscore.txt') as f:
    hiscoreStr=f.read()
if  hiscoreStr=='' :
    with open('hiscore.txt','w') as f:
        f.write(str(score))    # it take string    
elif int(hiscoreStr)<score :
    with open('hiscore.txt','w') as f:
        f.write(str(score))    # it take string 
# 2 Program to print table 2 to 20 in different file
for i in range(2,21):
    with open(f"Tables/Multiplication_table_of_{i}",'w') as f:
        for j in range(1,11):
            f.write(f"{i}x{j}={i*j}\n")
            if (j!=10):
                f.write("\n")
    
# 3 A file containing a word "Donkey" multiple we want to replace this and update file
with open("sample1.txt",'rt')as f:
         content=f.read()
content=content.replace("Donkey","s%^@s^%") 
with open("sample1.txt",'w')as f:
         f.write(content)  
#4 List of such word to be sensored    
words=["Donkey","Kaddu","Motu","Buddhu"]
with open("sample1.txt",'rt')as f:
         content=f.read()
for word in words:         

       content=content.replace(word,"s%^@s^%") 
with open("sample1.txt",'w')as f:
         f.write(content) 
#6 Program to mine a log file whether it contain python
with open("log.txt")as f:
    content= f.read()
if 'python' in content.lower():
     print("Yes python is present!")
else:
     print("No python is not present!")    
 # 7 Program to mine a log file find line number number whether it contain python 
content=True
i=1
with open("log.txt")as f:
    while content:
        content= f.readline()
        if 'Python' in content:# agar do line me python ho to bhi detect krke line no dega
            print(content)
            print(f"Yes python is present on line no {i} ")
            # print(i)
        i+=1
# 9 Make a copy of file
with open ("hiscore.txt",'rt') as f:
     content=f.read()
with open("copy.txt",'w') as f:
     f.write(content)   
# Program to find the file is identical and matches the content of another file              
file1='copy.txt'
file2='this.txt'
with open(file1) as f:
    f1=f.read()
with open(file2) as f:
    f2=f.read() 
if f1==f2 : 
    print("Files are identical!") 
else:                
    print("Files are identical!")     
# Program to wipe out content of a file
File="sample1.txt"
with open(File,"w")as f:
     f.write("")
# Program to rename a file
import os     
oldname="sample2.txt"
newname="renamed_by_python.txt"
with open(oldname,'rt') as f:
     content=f.read()
with open(newname,'w') as file:
     f.write(content)         
os.remove(oldname) 
               