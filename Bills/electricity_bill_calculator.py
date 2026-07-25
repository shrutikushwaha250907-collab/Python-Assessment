name=input("Enter your name:")
unit=float(input("Enter units consumed:"))
if unit<=100:
    print("Electricity bill is :",(unit*5))
else:
    print("Electricity bill is :",(unit*8))
    