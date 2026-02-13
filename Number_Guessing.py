import random

# 1. making the game
# description: instead of doing the game 3 times for different difficulities, taking the difficulity and starting the game.
# returning the attempts user have made to a set.
def game(difficulity: int):
    attempts = 0
    if difficulity == 1: # 1. Easy
        randomNumber = random.randint(1, 10)
    elif difficulity == 2: # 2. Medium
        randomNumber = random.randint(1, 50)
        
    elif difficulity == 3: # 3. Hard
        randomNumber = random.randint(1, 100)
    else:
        print("Error, please choose from given difficulity range.")
        return [] # returning empty set (Because the user did not play the game yet due to wrong difficulity user chose)
        
    attemptResult = 0
    while True:
        userChoice = int(input("Enter the guess: "))
        attempts += 1 # counter of attempts, will keep increasing if user didn't guess the number right.
        if randomNumber == userChoice:
            print(f"Congrats, you have made it with {attempts} attempts!")
            attemptResult = attempts
            break
        elif userChoice > randomNumber: # user choice higher than random number
            print(f"Hmm close, maybe you made it a bit higher, go lower, attempts: {attempts}")
        elif userChoice < randomNumber: # user choice lower than random number
            print(f"Not close, but you got it, go higher, attempts: {attempts}")
            
    return attemptResult

print("==========================================")
print("Number Guessing Game: by Asser Mohammed")
print("==========================================")
choice = 0
bestAttempts = [] # the set to make a list of best attempts user made
while True:
    print("1. Play.")
    print("2. Display the best attempts.")
    print("3. Exit")
    choice = int(input("Choose the number: "))
    if choice == 1: # 1. Play
        while True:
            choice = 0
            print("Choose the difficulity:")
            print("1. Easy (1 - 10)")
            print("2. Medium (1 - 50)")
            print("3. Hard (1 - 100)")
            choice = int(input("Choose the number: "))
            userAttempts = game(choice)
            bestAttempts.append(userAttempts) # the game will start and the result will be appended to the set
            choice = input("Do you want to replay? (y / n): ")
            if choice == 'n':
                break
            
    elif choice == 2: # 2. Display the best attempts.
        if bestAttempts:
            bestAttempts.sort()
            print("The best attempts are:")
            for attempt in bestAttempts:
                i = 1
                print(f"{i}. {attempt}")
            print("==================")
        else:
            print("No attempts yet.")
    elif choice == 3: # 3. Exit
        break