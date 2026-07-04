
# Store questions
questions = [
    {
        "question": "What is the capital of India?",
        "answer": "Delhi"
    },
    {
        "question": "2 + 3 = ?",
        "answer": "5"
    },
    {
        "question": "Python is a programming language? (Yes/No)",
        "answer": "Yes"
    }
]

question_list = list(
    map(
        lambda q: q["question"],
        questions
    )
)

print("=" * 50)
print("WELCOME TO THE QUIZ")
print("=" * 50)

print("\nQuestions:")

for question in question_list:
    print("-", question)


# Closure for scoring


def create_score_checker():

    score = 0

    def check(user_answer, correct_answer):

        nonlocal score

        if user_answer.lower() == correct_answer.lower():
            score += 1

        return score

    return check

# Score
score_checker = create_score_checker()

print("\nStart Answering\n")

#Ask questions
for question in questions:

    user_answer = input(question["question"] + " ")

    current_score = score_checker(
        user_answer,
        question["answer"]
    )

print("\n" + "=" * 50)
print("QUIZ COMPLETED")
print("=" * 50)

print("Final Score:", current_score)
print("Total Questions:", len(questions))

print(f"You scored {current_score}/{len(questions)}")