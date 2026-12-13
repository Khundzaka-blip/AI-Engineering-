def count_calls(func):
  count = 0

  def wrapper():
    nonlocal count
    count += 1
    print(f"Function was called - {count} - times!")
    return func()

  return wrapper


@count_calls
def hello():
  print("Hello!")

hello()
hello()
hello()
hello()
hello()  