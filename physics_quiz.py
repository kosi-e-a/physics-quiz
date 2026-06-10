import random
import datetime

questions = [
    {"question": "What is the unit of force?", "options": ["A. Joule", "B. Newton", "C. Watt", "D. Pascal"], "answer": "B"},
    {"question": "What is the speed of light?", "options": ["A. 3x10^8 m/s", "B. 3x10^6 m/s", "C. 3x10^10 m/s", "D. 3x10^4 m/s"], "answer": "A"},
    {"question": "What is the unit of electric current?", "options": ["A. Volt", "B. Ohm", "C. Ampere", "D. Watt"], "answer": "C"},
    {"question": "Which law states F=ma?", "options": ["A. Newton's 1st law", "B. Newton's 2nd law", "C. Newton's 3rd law", "D. Hooke's law"], "answer": "B"},
    {"question": "What is the unit of energy?", "options": ["A. Newton", "B. Pascal", "C. Watt", "D. Joule"], "answer": "D"},
    {"question": "What type of wave is sound?", "options": ["A. Transverse", "B. Electromagnetic", "C. Longitudinal", "D. Radio"], "answer": "C"},
    {"question": "What is the formula for kinetic energy?", "options": ["A. mgh", "B. 1/2mv^2", "C. mv", "D. Fd"], "answer": "B"},
    {"question": "What is the unit of resistance?", "options": ["A. Ampere", "B. Volt", "C. Ohm", "D. Watt"], "answer": "C"},
    {"question": "Which planet is closest to the sun?", "options": ["A. Earth", "B. Venus", "C. Mars", "D. Mercury"], "answer": "D"},
    {"question": "What is the acceleration due to gravity?", "options": ["A. 9.8 m/s^2", "B. 8.9 m/s^2", "C. 10.8 m/s^2", "D. 7.8 m/s^2"], "answer": "A"}
]

def run_quiz():
    print("=" * 40)
    print("   WELCOME TO PHYSICS QUIZ APP")
    print("=" * 40)
    name = input("Enter your name: ")
    print(f"\nHello {name}! Let's begin!\n")
    score = 0
    selected = random.sample(questions, 5)
    for i, q in enumerate(selected, 1):
        print(f"Question {i}: {q['question']}")
        for option in q["options"]:
            print(f"  {option}")
        answer = input("Your answer (A/B/C/D): ").upper()
        if answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Answer is {q['answer']}\n")
    print("=" * 40)
    print(f"Quiz Complete! {name} scored {score}/5")
    if score == 5:
        print("Excellent!")
    elif score >= 3:
        print("Good job!")
    else:
        print("Keep studying!")
    print("=" * 40)
    with open("results.txt", "a") as f:
        f.write(f"{name} - {score}/5 - {datetime.datetime.now()}\n")
    print("Result saved!")

run_quiz()
