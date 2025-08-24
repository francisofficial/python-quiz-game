import random

# List of quiz questions, choices, and answers
questions = [
    {
        "question": "What is the keyword to define a function in Python?",
        "choices": ["func", "def", "function", "define"],
        "answer": "def"
    },
    {
        "question": "Which movie won the Oscar for Best Picture in 2020?",
        "choices": ["Parasite", "Joker", "1917", "Ford v Ferrari"],
        "answer": "Parasite"
    }
]

def play_quiz():
    score = 0
    random.shuffle(questions)  # Shuffle questions each round
    for q in questions:
        print(q["question"])
        for idx, choice in enumerate(q["choices"], 1):
            print(f"{idx}. {choice}")
        user_input = input("Enter the number of your answer: ")
        try:
            selected = int(user_input) - 1
            if q["choices"][selected] == q["answer"]:
                print("Correct!\n")
                score += 1
            else:
                print(f"Wrong! The correct answer is {q['answer']}\n")
        except (ValueError, IndexError):
            print("Invalid input. Moving to next question.\n")
    print(f"Your score: {score}/{len(questions)}")

def main():
    while True:
        play_quiz()
        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()