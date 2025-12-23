# QN.6

sentence = input("Enter a sentence: ")

words = sentence.split()

word_count = {}

for w in words:
    w = w.lower()
    word_count[w] = word_count.get(w, 0) + 1

print("\nWord frequency in alphabetical order:")

for word in sorted(word_count):
    print(word, ":", word_count[word])