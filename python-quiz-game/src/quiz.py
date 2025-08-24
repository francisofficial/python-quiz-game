class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.question_index = 0

    def ask_question(self):
        if self.question_index < len(self.questions):
            question = self.questions[self.question_index]
            print(question['question'])
            for idx, option in enumerate(question['options']):
                print(f"{idx + 1}. {option}")
            answer = input("Please enter the number of your answer: ")
            self.check_answer(answer, question['answer'])
            self.question_index += 1
        else:
            print("No more questions available.")

    def check_answer(self, answer, correct_answer):
        try:
            if int(answer) - 1 == correct_answer:
                print("Correct!")
                self.score += 1
            else:
                print("Wrong answer.")
        except (ValueError, IndexError):
            print("Invalid input. Please enter a valid option number.")

    def calculate_score(self):
        total_questions = len(self.questions)
        print(f"You scored {self.score} out of {total_questions}.")