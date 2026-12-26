# Game:Rock Paper or Scissors
import random 
def gameWin(comp,you):
    #if two variables are equal
    if comp==you:
       return None
    # check all possibilities with Rock    
    elif comp=='r':
        if you=='p':
          return True
        elif you=='s':
          return False
# check all possibilities with Paper
    elif comp=='p':
        if you=='s':
          return True
        elif you=='r':
          return False
# check all possibilities with Scissor
    elif comp=='s':
        if you=='r':
          return True
        elif you=='p':
          return False
print("Comp Turn: Rock(r) Paper(p) or Scissor(s)?")       
randomno=random.randint(1,3) 
if randomno==1:
   comp='r'
elif randomno==2:
    comp='p'
else:
    comp='s'
you=input("Your Turn:Rock(r) Paper(p) or Scissor(s)?")  
a=gameWin(comp,you)
print(f"Comp choose: {comp}")
print(f"You  choose: {you}")
if a==None:
   print("The game is tie!")
elif a:
   print("You Win the game!")   
else:
   print("You lose  the game!")   