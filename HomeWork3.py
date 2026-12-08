def count_words(sentence):
  words = sentence.lower().split()
  word_count = {}

  for word in words:
    word = word.strip(".,!?;")

    if word in word_count:
      word_count[word] += 1
    else:
      word_count[word] = 1

  return word_count

sentence = input("Enter a sentence: ")
print("Word Count: ", count_words(sentence))