payment = 50 
    
print(f"Reamining to be paid: {payment} GEL")


while payment > 0:
  money = int(input("Insert a banknote: "))

  if money != 5 and money != 10 and money != 20:
    print("Insert a valid banknote!!!")
  else:
    payment = payment - money

    if payment > 0:
      print(f"Reamining to be paid: {payment} GEL")

if payment < 0:
  print(f"Your change is: {0 - payment} GEL")  #0 უარყოფით რიცხვს გაადაქცვევს დადებითად რითიც ხურდა დადებითი გამოვა
else:
  print("You do not get any change.")     
