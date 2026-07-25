def create_cart():
    cart = []
    def add_to_cart(product_name, price):
        item = {"product": product_name, "price": price}
        cart.append(item)
        print(f"Added {product_name} to your cart.")    
    def display_cart():
        if not cart:
            print("Your cart is empty.")
            return
        print("Shopping Cart Items")
        total = 0
        for item in cart:
            print(f"{item['product']}: ${item['price']:}")
            total += item['price']
        print(f"Total Amount: ${total:}")
        
    return add_to_cart, display_cart

add_item, show_cart = create_cart()

add_item("Earbuds",1000)
add_item("Mouse", 250)
add_item("Headphones", 500)

show_cart()
