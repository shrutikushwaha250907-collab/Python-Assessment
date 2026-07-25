# Movie Ticket Booking System

name = input("Enter customer name: ")
tickets = int(input("Enter number of tickets: "))

# Ticket price
ticket_price = 200

total = tickets * ticket_price

if tickets > 5:
    discount = total * 0.10
    final_amount = total - discount
else:
    final_amount = total

print("\n----- Movie Ticket Bill -----")
print("Customer Name:", name)
print("Number of Tickets:", tickets)
print("Ticket Price: ₹", ticket_price)
print("Final Amount: ₹", final_amount)