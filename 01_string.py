# chapter:3  Strings
a="Priyal's"  #--->using this if you have single quotes in your strings
print(a)
print(type(a))
b='Priyal"s'#--->using this if you have double quotes in your strings
print(b)
print(type(b))
c='''Priyal's and Priyal"s'''  #--->using this if you have single quotes in your strings
print(c)
print(type(c))
# string slicing
greeting="Good Morning ,"
name="Priyal"
print(greeting+name) # concatinate function
print(type(name))
name="Priyal"
print(name[0])
# print(name[6])
# name[5]=i it does not work because string assignment is not support
print(name[0:3])
print(name[1:4])
print(name[:4]) # is same as name[0:4]
print(name[0:]) # considered length os string as ending name[0:6]
c=name[-5:-1] # is same as [1:5]
print(c)
d="Harry"
print(d[-4:-1])  # is same as [1:4]
d=name[1:4:1]# skip value with slicing [start, stop,step]
print(d)# no skip any character 
d=name[1:4:2]#  skip once character in output
print(d)
name="HarryIsGood"
d=name[0::2]
print(d)
d=name[::-1]
print(d)
# string function 
story="once upon a time there was a youtuber named Harry who uploaded python course with notes"
print(story[0:5])
print(len(story))
print(story.endswith("notes"))
print(story.count("a"))
print(story.count("python"))
print(story.capitalize())# first word in capital letter
print(story.find("youtuber"))#Give number of positionb of that string & find string of first occurence 
print(story.find("Hello")) # give -1 for string is not present 
print(story.replace("Harry","CodeWithHarry"))# change all occurences of Harry
# escape sequence character (newline(/n),Tab(/t),single quotes(\'),backslash\\)
story1="Harry is good.\n He\tis very good"# \n for new line and \t for space
print(story1)
# Practice set:1.Display a user entered name followed by Good afternoon with input function
name=input("Enter your name:")
print("Good Afternoon, "+ name) 
# 2.Program to fill in a letter template given below with name and date
# letter='''Dear<|NAME|>,you are selected!,<|DATE|>'''
letter='''Dear <|Name|>,
Greeting from ABC coding house.I am happy to tell you about your selection.
You are selected!
Have a great day ahead!
Thanks and regards,
Bill
Date:<|DATE|> 
'''
name=input("Enter your Name:")
date=input("Enter Date:")# CTRL+D
letter=letter.replace("<|Name|>",name)
letter=letter.replace("<|DATE|>",date)
print(letter)
# 3.Detect double space in a string
st="This is a string with double  spaces"
doubleSpaces=st.find("  ")# double space is present give position number  and  is not give -1
print(doubleSpaces)
# 4. Replace double space problem with single space

st1="This is a string with double    spaces"
st1=st1.replace("  " , " ")# double space is present give position number  and  is not give -1
print(st1)# agar 4 bar space h to ye 2 part krke ek ek dono teraf se  space hta dega or ek new  double dega(2-1)(2-1) 
# Display letter and format using escape character 
# letter="Dear Harry,This python course is nice .Thanks!"
letter="Dear Harry,This python course is nice.Thanks!"
print(letter)
formatted_letter="Dear Harry,\n\tThis python course is nice.\nThanks!"
print(formatted_letter)



















      


