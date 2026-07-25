import numpy as np
num = int(input("Guess a number between 1 to 50 :"))
arr = np.random.randint(1,51)
if num == arr:
    print("Congrats,you guessed it right!")
else:
    print("Bad Luck,try again!")
print (f"{arr} was your number")