## Computer Science Classwork - 18/09/2025

correct = False
turns = 5

# Header text
print("##########################\n##\tHangman\t\t##\n##########################\n\n")

answer = input("Player One: Please type in your answer... ").lower()
hiddenAnswer = "*" * len(answer)
# clear screen
print("\n" * 100) 


# Begin guessing
print("\tPlayer Two")
print("Word to guess: ", hiddenAnswer)
while correct == False:
    guess = input("Please guess a letter... ").lower()
    if len(guess) == 1 and guess.isalpha():
        guessed = False
        for i in range(len(answer)):
            if answer[i] == guess:
                hiddenAnswer = hiddenAnswer[:i] + guess + hiddenAnswer[i + 1:]
                guessed = True
        if hiddenAnswer == answer:
            print("Well done!! You win! The word was", answer.upper())
            break
        if guessed == True:
            print("Correct! Your new hint is:", hiddenAnswer)
        else:
            turns -= 1 
            print("Incorrect! You have", turns, "turns remaining.")
            
        
        
        if turns == 0:
            print("You lose! Play again?")
            break
    else:
        print("Invalid guess, try again!") 