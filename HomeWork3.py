import random

nums = []

for i in range(20):
  nums.append(random.randint(-50, 50))

even_nums = []

for i in nums:
  if i % 2 == 0:
    even_nums.append(i)

print(f"first list: ", nums)
print(f"even numbers: ", even_nums)