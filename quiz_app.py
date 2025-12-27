questions=[
    {
        "question": "What is the capital of India?",
        "options":["(a)Mumbai","(b)Lucknow","(c)Delhi","(d)None of these"],
        "answer": "C" 
    },
    {
        "question":"Which language is used for web apps?",
        "options":["(a)Javascript","(b)Python","(c)JAVA","(d)all of these"],
        "answer":"D"
    },
    {
    "question": "Which symbol is used to define a function in Python?",
    "options": ["(a)func", "(b)define", "(c) def", "(d)function"],
    "answer": "C"
},
{
    "question": "Which data type is used to store text in Python?",
    "options": ["(a)int", "(b)float", "(c)list", "(d)str"],
    "answer": "D"
},
{
    "question": "Which keyword is used for a loop in Python?",
    "options": ["(a)loop", "(b)for", "(c)repeat", "(d)iterate"],
    "answer": "B"
}

]
score=0
for q in questions:
    print("\n"+ q["question"])
    for option in q["options"]:
        print(option)

    user_answer=input("Enter your answer (a/b/c/d):").upper()

    if user_answer == q["answer"]:
        print("correct")
        score +=1
    else:
        print("Wrong")

print("\nQuiz Completed!")
print(f"Your Score : {score}/{len(questions)}")