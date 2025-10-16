import pandas as pd # student and teachers data
import random # import random for quizzes and small questions

print("Hello, Welcome to Educonnect!")
print("We are excited to help you connect with tutors and students.")
name = input("What is your name? ")
print("Let's get started, " + name + "!") # Greet the user by name
 
print("Help us provide you with the best experience by answering a few questions.") #Ask the user info

# Check if it looks like an email
while True:
    email = input("What is your email address? ")
    if "@" in email and "." in email:
        print("Thank you! Your email has been recorded:", email)
        break  # Exit the loop if the email is valid
    else:
        print("Invalid email. Please enter a valid email address.")

subject = input("What subject do you need help with? Math, Biology or History? ")
if subject.lower() not in ['math', 'biology', 'histroy']:
    print("Sorry, we currently only support Math, Biology, and History.")
    subject = input("Please choose on of these subjects: Math, Biology or History? ")

# If the answer is incorrect, repeat the question
while subject not in ['Math', 'Biology', 'History']:
    subject = input("Invalid subject. Please enter Math, Biology or History: ")

# Handle valid subjects
if subject.lower() == "math":
    print("You chose Math! let's get started.")
elif subject.lower() == "biology":
    print("You chose Biology! let's get started.")
elif subject.lower() == "history":
    print("You chose History! let's get started.")
else:
    print("That’s not a valid option.")


