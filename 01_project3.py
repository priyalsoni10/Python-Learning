# Generate random number and ask user to guess it and if user guess the  higher number or lower number than generate number print message  print message 
import random
randNumber=random.randint(1,100)# generate number including 1st and last number
# print(randNumber)
userGuess=None
guesses=0
while (userGuess!=randNumber):
  userGuess = int(input("Enter your guess:"))
  guesses+=1
  if (userGuess==randNumber):
    print("Your guess is correct!")
  else: 
    if(userGuess>randNumber):
       print("Your guess is incorrect!\nEnter a smaller number! ")  
    else:
      print("Your guess is incorrect!\nEnter a larger number! ")     
print(f"your took {guesses} chance to guess correct!")  
with open("hiscore1.txt","rt")  as f:
  highscore1=int(f.read())
if(guesses<highscore1):    
   print("You have just broken the  highscore! ")
   with open("hiscore1.txt","w")  as f:
      f.write(str(guesses))