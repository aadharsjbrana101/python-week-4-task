# QN.2
dictionary = {}
unique_words = set()
user_input = int(input("How many words do you want to add : "))
for i in range(1, user_input + 1):
    choice = int(input("1. Add\n2. Display \n3. Remove\n4.Exit "))
    if choice == 1:
        word = input("Enter the word: ")
        if word in unique_words:
            print(f"{word} already exists in the dictionary.")
        else:
            meaning = input("Enter the meaning: ")
            dictionary[word] = meaning
            unique_words.add(word)
    elif choice == 2:
        for i, j in dictionary.items():
            print(i, " ", j)
    elif choice == 3:
        word = input("Enter the word to remove: ")
        if word not in unique_words:
            print(f"{word} does not exist in the dictionary.")
        else:
            dictionary.pop(word)
            unique_words.remove(word)
    else:
        break
print(unique_words)
