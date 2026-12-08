from functools import reduce

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]

cheap = list(filter(lambda product: product["price"] < 100, products))
print("Cheap products: ", cheap)

product_info = list(map(lambda product: f"{product['name']} - ${product['price']}", products))
print("Product info: ", product_info)

sorted_products = sorted(products, key=lambda product: product["price"])
print("Sorted products: ", sorted_products)

total_price = reduce(lambda total, product: total + product["price"], products, 0)
print("Total price: ", total_price)