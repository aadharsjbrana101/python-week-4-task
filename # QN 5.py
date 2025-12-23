# QN.5

sentence = input("Enter a sentence: ")

words = sentence.split()

total_words = len(words)

unique_set = set()

for i in words:
    unique_set.add(i.lower())

print("Total number of words:", total_words)
print("Total unique words:", len(unique_set))

