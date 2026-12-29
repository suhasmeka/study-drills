import json
import random
from extract import extract_text
from generate import generate_questions
#generates questions from the text.
text = extract_text("Midterm_1.pdf")
questions = generate_questions(text, count=10)
random.shuffle(questions)
#checks topics and picks the topics from the json file
topic = input("Enter a topic: ")
if topic == "all":
    choices = questions
else:
    choices = []
    for q in questions:
        if q['topics'] == topic:
            choices.append(q)
if not choices:
    print("No questions found for that topic.")
    exit()


#score checker
score = 0
missed = []
for q in choices: 
    print(q['prompt'])
    guess = input("Your answer: ")
    if guess.strip().lower() == q['answer'].lower():    
        print('correct')
        score += 1
    else:
        print("Nope, answer was:", q['answer'])
        missed.append(q['prompt'])

print(f"Score: {score}/{len(choices)}")
if missed: 
    print("You missed the following questions:")
    for m in missed:
        print("-", m)
else:
    print('perfect score!')
