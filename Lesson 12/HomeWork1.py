def fee(func):
  def wrapper(balance, money):
    money += 1

    if balance >= money:
      return func(balance, money)
    else:
      return "Not Enough Money!!!"


  return wrapper

@fee
def pay(balance, money):
  balance -= money
  return balance

print(pay(100, 50))
print(pay(50, 150))
 