number=25
attempts=0

print("welcome to number guessing game!")
print("guess a number between 1 and 50")

while True:
    guess= int(input("enter your guess:"))
    attempts+=1

    if guess==number:
        print("Congratulations! Correct Guess!")
        print("Attempts:", attempts)
        break
    elif guess<number:
        print("Too Low! Try Again")
    else:
        print("Too High! Try Again")
