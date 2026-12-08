def sum(numbers):
  if numbers == 1:
    return 1

  return numbers + sum(numbers - 1)

print(sum(5))