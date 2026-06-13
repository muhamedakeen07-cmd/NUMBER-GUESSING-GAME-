#number guessing game 
import random

lowest_nunm = 1 
highest_nunm = 100
answer = random.randint(lowest_nunm, highest_nunm)
guesses = 0 
is_runinng = True 

print("Welcome to the Number Guessing Game!")
print(f"I'm thinking of a number between {lowest_nunm} and {highest_nunm}. Can you guess it?")

while is_runinng:
        guess = input("ENTER YOUR GUEES: ")
        if guess.isdigit():
                guess = int(guess)
                guesses += 1

                if guess < lowest_nunm or guess > highest_nunm:
                        print("The number is out of range!")
                        print(f"Please select a number between {lowest_nunm} and {highest_nunm}")
                elif guess < answer:
                        print("Too low! Try again.")
                elif guess > answer:
                        print("Too high! Try again.")
                else: 
                    print(f"Congratulations! You've guessed the number {answer} in {guesses} guesses.")
                    is_runinng = False
                
        else:
                print("invalid guess")
                print(f"pls select a number between {lowest_nunm} and {highest_nunm}")
    
