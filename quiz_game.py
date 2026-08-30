# Python Quiz Game
# CloudExify Internship 2026 - Project 3
# Author: Saher Irfan | Reg No: CX-INT-2026-PY-0035

import random

HIGH_SCORE_FILE = "highscore.txt"
QUESTIONS_PER_ROUND = 10

question_bank = [
    {"q": "What does len('hello') return?", "options": {"A": "4", "B": "5", "C": "6", "D": "Error"}, "correct": "B"},
    {"q": "Which symbol starts a comment in Python?", "options": {"A": "//", "B": "#", "C": "--", "D": "/*"}, "correct": "B"},
    {"q": "What is the result of 10 % 3?", "options": {"A": "3", "B": "0", "C": "1", "D": "3.33"}, "correct": "C"},
    {"q": "Which keyword is used to create a function?", "options": {"A": "func", "B": "def", "C": "function", "D": "lambda"}, "correct": "B"},
    {"q": "What type is the value True?", "options": {"A": "int", "B": "str", "C": "bool", "D": "float"}, "correct": "C"},
    {"q": "Which method adds an item to the end of a list?", "options": {"A": "add()", "B": "push()", "C": "append()", "D": "insert()"}, "correct": "C"},
    {"q": "What does the range(5) function generate?", "options": {"A": "1 to 5", "B": "0 to 4", "C": "0 to 5", "D": "1 to 4"}, "correct": "B"},
    {"q": "How do you open a file for writing in Python?", "options": {"A": "open('f','r')", "B": "open('f','w')", "C": "open('f','x')", "D": "open('f','app')"}, "correct": "B"},
    {"q": "Which loop is best when you know the number of repeats?", "options": {"A": "while", "B": "for", "C": "do-while", "D": "repeat"}, "correct": "B"},
    {"q": "What does the input() function always return?", "options": {"A": "int", "B": "float", "C": "str", "D": "bool"}, "correct": "C"},
    {"q": "Which of these creates an empty dictionary?", "options": {"A": "[]", "B": "()", "C": "{}", "D": "\"\""}, "correct": "C"},
    {"q": "What is the output of print(3 == 3.0)?", "options": {"A": "False", "B": "True", "C": "Error", "D": "None"}, "correct": "B"},
    {"q": "Which module lets you generate random numbers?", "options": {"A": "math", "B": "random", "C": "os", "D": "sys"}, "correct": "B"},
    {"q": "What does 'break' do inside a loop?", "options": {"A": "Skips one turn", "B": "Ends the loop immediately", "C": "Restarts the loop", "D": "Pauses the loop"}, "correct": "B"},
    {"q": "Which operator checks 'not equal to'?", "options": {"A": "<>", "B": "!=", "C": "==!", "D": "~="}, "correct": "B"},
    {"q": "What is the correct file extension for Python files?", "options": {"A": ".pt", "B": ".python", "C": ".py", "D": ".pyt"}, "correct": "C"},
    {"q": "Which of these is a mutable data type?", "options": {"A": "tuple", "B": "str", "C": "list", "D": "int"}, "correct": "C"},
    {"q": "What does str.upper() do?", "options": {"A": "Removes spaces", "B": "Converts to uppercase", "C": "Reverses text", "D": "Counts characters"}, "correct": "B"},
]


def load_high_score():
    try:
        with open(HIGH_SCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def update_high_score(new_score):
    best = load_high_score()
    if new_score > best:
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(new_score))
        return True
    return False


def ask_one(item, position, total):
    print(f"\nQ{position}/{total}: {item['q']}")
    for letter, text in item["options"].items():
        print(f"   {letter}) {text}")

    while True:
        choice = input("Your answer: ").strip().upper()
        if choice in item["options"]:
            break
        print("Please answer with A, B, C, or D.")

    if choice == item["correct"]:
        print("✔ Correct!")
        return True
    else:
        right_text = item["options"][item["correct"]]
        print(f"✘ Not quite — correct answer was {item['correct']}) {right_text}")
        return False


def grade_for(percent):
    if percent >= 90:
        return "A", "Outstanding!"
    if percent >= 80:
        return "B", "Great job!"
    if percent >= 70:
        return "C", "Good effort."
    if percent >= 60:
        return "D", "You passed — room to improve."
    return "F", "Keep practicing, you'll get there."


def run_round():
    round_questions = question_bank.copy()
    random.shuffle(round_questions)
    round_questions = round_questions[:QUESTIONS_PER_ROUND]

    print("=" * 42)
    print("   CLOUDEXIFY PYTHON QUIZ GAME")
    print("=" * 42)
    print(f"Questions this round : {len(round_questions)}")
    print(f"Current high score   : {load_high_score()}")
    input("Press Enter to begin...")

    correct_count = 0
    for i, item in enumerate(round_questions, start=1):
        if ask_one(item, i, len(round_questions)):
            correct_count += 1

    percent = (correct_count / len(round_questions)) * 100
    letter, remark = grade_for(percent)

    print("\n" + "=" * 42)
    print("   ROUND FINISHED")
    print("=" * 42)
    print(f"Score      : {correct_count}/{len(round_questions)}")
    print(f"Percentage : {percent:.1f}%")
    print(f"Grade      : {letter}  — {remark}")

    if update_high_score(correct_count):
        print(f"🏆 New high score: {correct_count}!")


def main():
    while True:
        run_round()
        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing — see you next time!")
            break


if __name__ == "__main__":
    main()