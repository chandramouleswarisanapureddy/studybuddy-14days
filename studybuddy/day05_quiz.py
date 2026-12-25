from studybuddy.day05_chains import make_quiz

topic = input("Enter quiz topic: ")
quiz = make_quiz(topic)

score = 0

print("\n===== STUDYBUDDY QUIZ =====")

for i, question in enumerate(quiz.questions, start=1):
    print(f"\nQ{i}. {question.question}")

    for j, option in enumerate(question.options, start=1):
        print(f"{j}. {option}")

    while True:
        try:
            answer = int(input("Your answer (1-4): "))
            if 1 <= answer <= 4:
                break
            print("Choose a number between 1 and 4.")
        except ValueError:
            print("Please enter a valid number.")

    if answer - 1 == question.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct answer:", question.options[question.correct_index])

print(f"\nYour final score: {score}/{len(quiz.questions)}")
