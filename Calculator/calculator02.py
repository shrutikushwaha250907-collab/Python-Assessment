#switch case  use
num1 = int(input("Enter your 1st num: "))
num2 = int(input("Enter your 2nd num: "))
print("Enter 1 to add")
print("Enter 2 to subtract")
print("Enter 3 to multiply")
print("Enter 4 to divide")
calculate = int(input("Enter 1,2,3 or 4 :"))
match calculate:
    case 1:
        print(num1+num1)
    case 2:
        print(num1-num2)
    case 3:
        print(num1*num2)
    case 4:
        if num2==0:
            print("cannot divide by 0")
        else:
         print(num1/num2)
