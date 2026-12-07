def check_text(text):
  count = 0

  for letter in text:
    if letter.isupper():
      count += 1

  return count, text.upper()

upper_text = input("Enter text: ")
upper_text = check_text(upper_text)

print("Big Letters: ", upper_text[0])
print("Uppercase Text: ", upper_text[1])