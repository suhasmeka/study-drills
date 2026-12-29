questions = [
    {"topics": "integerals", "prompt": "What is the derivative of x^2", "answer": "2x"},
    {"topics": "integerals", "prompt": "What is the integral of 2x", "answer": "x^2+C"},
    {"topics": "derivatives", "prompt": "What is the derivative of x^2", "answer": "2x"},
    {"topics": "trig", "prompt": "What is the trig of sin(x)", "answer": "cos(x)"},
    {"topics": "limits", "prompt": "What is the limit of sin(x) as x approaches 0", "answer": "0"}




]
score = 0
missed = []
for q in questions: 
    print(q['prompt'])
    guess = input("Your answer: ")
    if guess.strip().lower() == q['answer'].lower():
        print('correct')
        score += 1
    else:
        print("Nope, answer was:", q['answer'])
        missed.append(q['prompt'])

print(f"Score: {score}/{len(questions)}")
if missed: 
    print("You missed the following questions:")
    for m in missed:
        print("-", m)
else:
    print('perfect score!')
