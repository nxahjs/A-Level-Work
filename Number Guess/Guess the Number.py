from random import randint
numbers = randint(1000,9999)
guessed = False

# Set number of turns
turns = 12

print("Welcome... I am thinking of a 4 digit number.\nYou have 12 attempts to beat me.\n\n")


while guessed == False:
    guess = input("What is your guess?\n")
    # Validate guess
    if len(guess) != 4:
        print("Invalid number! One turn has been used.")
    else:
        if guess == str(numbers):
            print("Hurray! You win!")
            guessed = True
        else:
            totalCorrect = 0
            for i in range(4):
                    if guess[i] == str(numbers)[i]:
                        totalCorrect += 1

            print("You had",  str(totalCorrect), "in the right position! Try again!")
    
    # Decrement turn counter
    turns -= 1
    if turns == 0:
        break
        
if guessed == False:
    print("I win!! The number I was thinking of was " + str(numbers))