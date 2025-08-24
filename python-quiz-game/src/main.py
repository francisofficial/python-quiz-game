# filepath: /python-quiz-game/python-quiz-game/src/main.py

from quiz import Quiz
from questions import question_list
from utils import display_message

def main():
    display_message("Welcome to the Python Quiz Game!")
    while True:
        quiz = Quiz(question_list)
        quiz.start()
        display_message(f"Your final score is: {quiz.calculate_score()}/{len(question_list)}")
        
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            display_message("Thank you for playing!")
            break

if __name__ == "__main__":
    main()