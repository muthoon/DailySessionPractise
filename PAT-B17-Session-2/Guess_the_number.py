# Create a game to play guessing of numbers


# Define a range for guessing
# You need to ask for guessing number
# Conditional check to validate the guess
# Add re-attempting


from random import randint

number = randint(10, 50)   # fixed: randint does not take named arguments
attempts = 3
print("Welcome to the Number Guessing Game!")
for i in range(attempts):
    user_guess = int(input(f"Attempt {i + 1}: Enter your guessed number between 1 - 50: "))

    if user_guess == number:
        print("Congratulations, you guessed it!")
        break
    elif i < attempts - 1:
        print("Wrong guess, try again.")
    else:
        print(f"Sorry, you've used all attempts. The correct number was {number}.")





















# from random import randint
# number = randint(a=10,b=50)
# attempts = 3
# for i in range(attempts):
#     user_guess = int(input(f"Attempt {i + 1}: Enter your guessed number between 1 - 50:"))
#
#             if user_guess == number:
#                 print("Congratulations, you guessed it!")
#                 break
#             elif i < attempts - 1:
#                 print("Wrong guess, try again.")
#             else:
#                 print(f"Sorry, you've used all attempts. The correct number was {number}.")





# from random import randint
#
# # Generate a random number between 10 and 50
# number = randint(10, 50)
#
# print("🎮 Welcome to the Number Guessing Game!")
# print("Guess a number between 10 and 50.")
# print("You have 3 attempts.\n")
#
# # Allow up to 3 attempts
# attempts = 3
#
# for i in range(attempts):
#     try:
#         user_guess = int(input(f"Attempt {i + 1}: Enter your guess: "))
#
#         if user_guess == number:
#             print(f"🎉 Congratulations!!! You guessed it right in {i + 1} attempt(s)!")
#             break
#         else:
#             if i < attempts - 1:
#                 print("❌ Wrong guess, try again.")
#             else:
#                 print(f"😢 Sorry, you've used all attempts. The correct number was {number}.")
#     except ValueError:
#         print("⚠️ Please enter a valid number.")