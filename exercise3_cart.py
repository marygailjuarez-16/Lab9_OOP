class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def is_available(self, quantity):
        return quantity > 0 and self.stock >= quantity

    def reduce_stock(self, quantity):
        if self.is_available(quantity):
            self.stock -= quantity
            return True
        return False

    def __str__(self):
        return f"{self.name} (P{self.price:,.2f} | Stock: {self.stock})"


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.name} x{self.quantity} = P{self.subtotal():,.2f}"


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, product, quantity):
        if not product.is_available(quantity):
            return f"Cannot add {quantity} x {product.name}. Insufficient stock."

        if product.name in self.items:
            self.items[product.name].quantity += quantity
        else:
            self.items[product.name] = CartItem(product, quantity)

        product.reduce_stock(quantity)
        return f"Added {quantity} x {product.name} to cart."

    def remove_item(self, product_name):
        if product_name in self.items:
            removed = self.items.pop(product_name)
            removed.product.stock += removed.quantity
            return f"Removed {product_name} from cart."
        return f"{product_name} is not in the cart."

    def calculate_total(self):
        return sum(item.subtotal() for item in self.items.values())

    def checkout(self):
        print("=== Cart Summary ===")
        if not self.items:
            print("Your cart is empty.")
            return
        for item in self.items.values():
            print(item)
        print(f"Total Amount Due: P{self.calculate_total():,.2f}")


mouse = Product("Wireless Mouse", 650, 10)
keyboard = Product("Mechanical Keyboard", 2400, 5)

cart = ShoppingCart()
print(cart.add_item(mouse, 2))
print(cart.add_item(keyboard, 1))
print(cart.add_item(keyboard, 6))
cart.checkout()

print(cart.remove_item("Wireless Mouse"))
cart.checkout()