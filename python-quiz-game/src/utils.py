def display_message(message):
    print(message)

def format_score(score, total):
    return f"Your score: {score}/{total}"

def validate_input(user_input, valid_options):
    return user_input in valid_options