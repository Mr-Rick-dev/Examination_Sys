correct_answers = ["B", "C", "D", "B", "B"]
user_answers = []
stack = []
incorrect = 0
correct = 0
is_running = True

questions = [
    "1. What is the output of print(2 ** 3)?\nA) 6\nB) 8\nC) 9\nD) 5",

    "2. Which keyword is used to define a function in Python?\nA) function\nB) define\nC) def\nD) fun",

    "3. Which data type is immutable in Python?\nA) List\nB) Dictionary\nC) Set\nD) Tuple",

    "4. What does len('Python') return?\nA) 5\nB) 6\nC) 7\nD) 8",

    "5. Which operator is used for floor division?\nA) /\nB) //\nC) %\nD) *"
]

# while is_running:
#     print("========== QUIZ MENU ==========")
#     print("1. Start Quiz")
#     print("2. Next Question")
#     print("3. Previous Question")
#     print("4. Skip Question")
#     print("5. Change Answer")
#     print("6. Finish Quiz")
#     choice = int(input("Enter your choice: "))

for display in range(len(questions)):

    print(questions[display])

    skip = input("Want to skip? (y/n): ")
    if display > 0:
        stack.append(questions[display-1])
    else :
       print("1. What is the output of print(2 ** 3)?\nA) 6\nB) 8\nC) 9\nD) 5")
       
    if skip == "y":
        print("")
    else:
      inp = input("Enter your answer: ").upper()

      if correct_answers[display] == inp:
        correct += 1
      else:
        incorrect += 1

      ch = input("Change answer? (y/n): ")

      if ch == "y":
        inp = input("Enter your answer: ").upper()

        if correct_answers[display] == inp:
            correct -= 1
        else:
            incorrect += 1
            correct -= 1

      previous = input("Wanna go for previous question? (y/n): ")
      if previous == "y":
          print(stack[-1])


print(f"Correct answers: {correct}")
print(f"Incorrect answers: {incorrect}")
