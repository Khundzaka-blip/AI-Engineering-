def sum_nums(count = 5):
  total = 0

  for i in range(count):
    num = int(input("Enter number: "))
    total += num

  return total

print("Sum of numbers: ", sum_nums())