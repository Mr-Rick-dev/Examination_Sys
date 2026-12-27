user_answers = {}
st = []
incorrect = 0
correct = 0
no_ans = 0
correct_answers = ["B", "C", "D", "B", "B"]
is_running = True

questions = [
    "1. What is the output of print(2 ** 3)?\nA) 6\nB) 8\nC) 9\nD) 5",

    "2. Which keyword is used to define a function in Python?\nA) function\nB) define\nC) def\nD) fun",

    "3. Which data type is immutable in Python?\nA) List\nB) Dictionary\nC) Set\nD) Tuple",

    "4. What does len('Python') return?\nA) 5\nB) 6\nC) 7\nD) 8",

    "5. Which operator is used for floor division?\nA) /\nB) //\nC) %\nD) *"
]

def display(qls):
    global st,user_answers , correct , incorrect, no_ans
    i = 0
    while i < len(qls):
        print("\n", qls[i])
        print("1. Try Answer")
        print("2. Skip Question")
        print("3. Previous Question")

        ch = input("Enter choice: ")

        if ch == "1":
            user_answers[i] = input("Enter your answer: ").upper()
            st.append(i)

            if correct_answers[i] == user_answers[i]:
                  correct += 1 
            else:
                  incorrect += 1

            change = input("Change answer? (y/n): ")

            if change == "y":
                 user_answers[i] = input("Enter your answer: ").upper()
                 if correct > 0  and incorrect > 0 :
                     correct -= 1
                     incorrect -= 1
                 if correct_answers[i] == user_answers[i]:
                     correct += 1 
                 else:
                     incorrect += 1
                 i += 1
            elif change == "n":
                i += 1
            else:
                print("Write 'y' or 'n'")
            
        elif ch == "2":
            st.append(i)
            i += 1
            no_ans += 1
            

        elif ch == "3":
            if len(st) > 0:
                i = st[-1]
                st.pop()
            else:
                print("No previous question!")
  
    print("\nAnswers:", user_answers)
    print(f"Correct: {correct}")
    print(f"Incorrect: {incorrect}")
    print(f"Not answered: {no_ans}")