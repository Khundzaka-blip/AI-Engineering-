def sep_nums(*args):
  even = []
  odd = []

  for num in args:
    if num % 2 == 0:
      even.append(num)
    else:
      odd.append(num)

  return even, odd

print("Even and Odd numbers: ", sep_nums(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))