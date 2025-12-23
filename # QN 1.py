# QN.1
user_input = input("Enter any word or sentence: ")

vowels = set()
check = "aeiouAEIOU"

for i in user_input:
    if i in check:
        vowels.add(i.lower())
print("Unique vowels found:", vowels)
print("Total number of unique vowels =", len(vowels))
