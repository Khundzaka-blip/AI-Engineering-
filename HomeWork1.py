products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]

# ა:

# for product in products:
#     for name in product:
#         print(name) 


# ბ:

sum = 0

for product in products:
    for name in product:
        price = product[name]["price"]
        quantity = product[name]["quantity"]
        sum = sum + (price * quantity)

print(sum)