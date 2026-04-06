
import random
computerguess=random.randint(1,101)
guess=None
tries=0
while(guess != computerguess):
    tries += 1
    guess=int(input("Enter your guess (1-100): "))
    if(guess<1 or guess>100):
        print("This number is not in limit ")
        continue
    if(guess>computerguess):
        print("Lower number please")
    elif(guess<computerguess):
        print("Higher number please") 
print("congratulations you won") 
print(f"you guessed {computerguess} number in {tries} tries")