#to make playable
#use pybag

#number guess game
import random
#import mod to end program
import sys

#set answer and guess empty
answer = 0
guess = 0
guesses = []

def quit(guess):
    sys.exit("Goodbye")

def play_again():
    #reset new game
    global answer
    answer = 0
    global guesses
    guesses = []
    global guess
    guess = 0
    pick_level()

def pick_level():
    level = input("Do you want to play on Easy, Medium, or Hard?\n")
    global answer
    if level.lower() == "easy":
        #set answer range easy
        answer = random.randint(1,10)
        print("You chose easy. Guess a number between 1 and 10")
        #print(answer)
    elif level.lower() == "medium":
        #set answer range to medium
        answer = random.randint(1,25)
        print("You chose easy. Guess a number between 1 and 25")
        #print(answer)
    elif level.lower() == "hard":
        #set range to hard
        answer = random.randint(1,100)
        print("You chose easy. Guess a number between 1 and 100")
        #print(answer)
    else:
        print("Sorry I didn't understand that, please try again.")
        pick_level()
    print("Press 'q' at any time to quit")
    get_guess()

def get_guess():
    global guess
    guess = input("\nYour guess: ")
    if guess == "q":
        quit(guess)
    else:
        results_loop(guess, answer)

def results_loop(guess, answer):
    #print(answer)
    while int(guess) != answer:
        if int(guess) > answer:
            print("\nToo high - Try again!")
            guesses.append(int(guess))
            print(f"Your guesses: {guesses}")
            get_guess()
        elif int(guess) < answer:
            print("\nToo low - Try again!")
            guesses.append(int(guess))
            print(f"Your guesses: {guesses}")
            get_guess()
        else:
            print("\nSorry there was an error. Try again")
            get_guess()
    else:
        if guess == "q":
            quit(guess)
        elif int(guess) == answer:
            print("Correct!!!")
            again = input("\nDo you want to play again? Y/N\n")
            if again == "y":
                play_again()
            elif again == "n":
                quit(guess)
            else:
                print("\nSorry I didn't understand that, please try again.")
                results_loop(guess, answer)

#play game
def play():
    pick_level()
    #get_guess()
    results_loop(guess, answer)


#start game
play()