# QN.3

import random

quiz_questions = {
    1: {
        "question": "What is the capital of Nepal?",
        "options": {
            "A": "Kathmandu",
            "B": "Pokhara",
            "C": "Biratnagar",
            "D": "Lalitpur",
        },
        "answer": "A",
    },
    2: {
        "question": "Python was developed by?",
        "options": {
            "A": "James Gosling",
            "B": "Elon Musk",
            "C": "Guido van Rossum",
            "D": "Bill Gates",
        },
        "answer": "C",
    },
    3: {
        "question": "Which programming language are we learning?",
        "options": {"A": "Java", "B": "Python", "C": "PHP", "D": "C"},
        "answer": "B",
    },
}
question_keys = list(quiz_questions.keys())
random.shuffle(question_keys)
score = 0

for key in question_keys:
    print("\n" + quiz_questions[key]["question"])
    for opt in quiz_questions[key]["options"]:
        print(opt, ":", quiz_questions[key]["options"][opt])
    ans = input("Enter your answer (A/B/C/D): ").upper()
    if ans == quiz_questions[key]["answer"]:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")
print("\nYour final score is:", score)

