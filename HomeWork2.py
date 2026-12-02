lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

unique_list = []

for i in lst:
  if i not in unique_list:
    unique_list.append(i)

print(unique_list)    