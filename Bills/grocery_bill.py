items = {
    "name": "price",
    "Rice": 50,
    "sugar": 80, 
    "salt": 30,
    "chips":20
    }
price = 0
n = int(input("Enter number of items to buy : "))
for step in range(n):
    i= input("Enter item name : ")
    q=int(input("Enter quantity of item : "))
    p = items.get(i)
    if p is not None:
        price += p * q
    else:
        print("not available")

if price>500:
    discount=price-price*10/100
    print(f"discounted bill : {discount}")
else:
    print(f"total bill :{price}")
    