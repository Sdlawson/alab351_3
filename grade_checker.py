grade = int(input("Enter your grade: "))
while grade < 0 or grade > 100:
    print("Invalid grade. Please enter a grade between 0 and 100.")
    grade = int(input("Enter your grade: "))
else:
    if grade >= 90:
        print("Your grade is: A\nCongratulations, you passed!")

    elif grade >= 80:
        print("Your grade is: B\nCongratulations, you passed!")
    elif grade >= 70:
        print("Your grade is: C\nCongratulations, you passed!")
    elif grade >= 60:
        print("Your grade is: D\nTry again, you need to improve")
    else:
        print("Your grade is: F\nTry again, you need to improve")

