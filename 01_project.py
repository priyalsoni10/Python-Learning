# Project 1:Game Snake Water or Gun
import random
# Snake ,Water or Gun
def gameWin(comp,you):
    # if two value are equal declare than tie
    if comp==you:
        return None
    # Check for all possibilies when computer choose s
    elif comp=='s':
        if you=='w':
           return False
        elif you=='g':
           return True  
    # Check for all possibilies when computer choose w
    elif comp=='w':
        if you=='g':
           return False
        elif you=='s':
           return True 
    # Check for all possibilies when computer choose g
    elif comp=='g':
        if you=='s':
           return False
        elif you=='w':
           return True  
print("Comp Turn:Snake(s) Water(w) or Gun(g)?")
randno=random.randint(1,3)
if randno==1:
    comp='s'
elif randno==2:  
    comp='w' 
else:
    comp='g'    
your=input("your Turn:Snake(s) Water(w) or Gun(g)?")
a=gameWin(comp,your)
print(f"Computer choose {comp}")
print(f"You choose {your}")
if a==None :
    print("The game is tie!")
elif a:
    print("You Win the game!")   
else:
    print("You lose the game!")     
