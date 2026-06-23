# Exercise 9 - Interactive Quiz with Difficulty Levels
questions = [
    ("What is the capital of Nigeria?", "abuja", "Easy", 2),
    ("How many days are in a week?", "7", "Easy", 2),
    ("What colour is a leaf?", "green", "Easy", 2),
    ("What is 5 + 3?", "8", "Easy", 2),
    ("Which native language is mainly spoken in Abia State?", "igbo", "Easy", 2),

    ("What is the capital of Abia State?", "umuahia", "Medium", 4),
    ("Which popular commercial city is in Abia State?", "aba", "Medium", 4),
    ("Which popular market is located in Aba?", "ariaria", "Medium", 4),
    ("What is Abia State slogan?", "gods own state", "Medium", 4),
    ("Which region of Nigeria is Abia State in?", "south east", "Medium", 4),

  ("In which town is Abia State University main campus located?", "uturu", "Hard", 6),
    ("Which city in Abia State is famous for trading and business?", "aba", "Hard", 6),
    ("Ariaria International Market is located in which Abia city?", "aba", "Hard", 6),
    ("What is another name people call Ariaria because of its business activities?", "china of africa", "Hard", 6),
    ("What is the name of the state-owned university in Uturu?", "abia state university", "Hard", 6)
] 
def run_quiz(level):
    score = 0
    total_points = 0
    question_count = 0

    print("Quiz Level:", level)

    for question in questions:
        quiz_question = question[0]
        correct_answer = question[1]
        difficulty = question[2]
        points = question[3]

        if difficulty == level:
            question_count = question_count + 1
            total_points = total_points + points

            print()
            print("Question", question_count)
            print(quiz_question)

            user_answer = input("Your answer: ")
            user_answer = user_answer.lower()

            if user_answer == correct_answer:
                print("Correct")
                score = score + points
            else:
                print("Wrong")
                print("Correct answer is:", correct_answer)

    print()
    print("Quiz completed")
    print("Your score is:", score)
    print("Total possible points:", total_points)

    if total_points > 0:
        percentage = (score / total_points) * 100
    else:
        percentage = 0

    print("Percentage:", round(percentage, 2), "%")

    if percentage >= 80:
        print("Performance: Excellent")
    elif percentage >= 60:
        print("Performance: Good")
    elif percentage >= 40:
        print("Performance: Fair")
    else:
        print("Performance: Poor")


print("INTERACTIVE QUIZ SYSTEM")
print("Choose a difficulty level")
print("Easy")
print("Medium")
print("Hard")

chosen_level = input("Enter level: ")

if chosen_level == "easy":
    chosen_level = "Easy"
elif chosen_level == "medium":
    chosen_level = "Medium"
elif chosen_level == "hard":
    chosen_level = "Hard"

if chosen_level == "Easy" or chosen_level == "Medium" or chosen_level == "Hard":
    run_quiz(chosen_level)
else:
    print("Invalid difficulty level")