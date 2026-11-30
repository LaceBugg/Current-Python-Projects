#for copy
# "Rock", "Paper", "Scissors", "Lizard", "Spock"
# Rock, Paper, Scissors, Lizard, Spock

#Rules
"""
Rock crushes Scissors
Rock crushes Lizard
Scissors Cuts Paper
Scissors decapitates Lizard
Paper Covers Rock
Paper disproves Spock
Lizard poisons Spock
Lizard eats Paper
Spock vaproizes Rock
Spock smashes Scissors
"""

#set global variables
player_choice = ""
ai_choice = ""
#set global list
ai_options = ["Rock", "Paper", "Scissors", "Lizard", "Spock"]

#import random choice
import random
#import sys for quit
import sys

#quit condition
def quit():
    print("Goodbye")
    sys.exit()

#play again condition
def get_play_again():
    play_again = input("\nDo you want to play again?\nY/N\n").lower()
    if play_again == "y":
        #restart at main
        main()
    elif play_again == "n":
        #call quit
        quit()
    elif play_again == "q":
        quit()
    else:
        print("Sorry I didn't understand that. Try again.")
        get_play_again()

#get ai choice
def get_ai_choice():
    #to change global ai choice
    global ai_choice
    ai_choice = random.choice(ai_options)
    #print(ai_choice + " from get ai")

#get play choice as input
def get_player_choice():
    #to change global player choice
    global player_choice
    #store input as lower
    player_choice = input("Rock, Paper, Scissors, Lizard, Spock...\n").lower() #does store as lower
    print("You chose " +player_choice.capitalize() +"\n") #+ " from get player") #does capitatilize
    #test keep ai choice
    #test print(ai_choice + " from get player")
    if player_choice == "q":
        quit()
    elif player_choice.capitalize() in ai_options:
        #verify input - send to results
        #print("Input verified")
        results_matrix()
    else:
        print("Sorry I didn't understand that. Try again")
        get_player_choice()

#results matrix based on player choice
def results_matrix():
    #no need for input varification
    if player_choice == "rock":
        player_rock()
    elif player_choice == "paper":
        player_paper()
    elif player_choice == "scissors":
        player_scissors()
    elif player_choice == "lizard":
        player_lizard()
    elif player_choice == "spock":
        player_spock()
    else:
        print("Sorry there was a problem somewhere. Please restart.")
        main()

#if player rock
def player_rock():
    #check stored variables
    #print(ai_choice + " ai")
    #print(player_choice + " player")
    if ai_choice == "Rock":
        #rock vs rock
        print("Rock Vs Rock\nIt's a Tie!")
    elif ai_choice == "Paper":
        #rock vs paper
        print("Paper Covers Rock\nYou lose!")
    elif ai_choice == "Scissors":
        #rock vs scissors
        print("Rock crushes Scissors\nYou win!")
    elif ai_choice == "Lizard":
        #rock vs lizard
        print("Rock crushes Lizard\nYou win!")
    elif ai_choice == "Spock":
        #rock vs spock
        print("Spock vaproizes Rock\nYou lose!")
    else:
        print("Sorry there was a problem somewhere. Please restart.")
        main()

#if player paper
def player_paper():
    if ai_choice == "Rock":
        #paper vs rock
        print("Paper Covers Rock\nYou win!")
    elif ai_choice == "Paper":
        #paper vs paper
        print("Paper Vs Paper\nIt's a Tie!")
    elif ai_choice == "Scissors":
        #paper vs scissors
        print("Scissors Cuts Paper\nYou lose!")
    elif ai_choice == "Lizard":
        #paper vs lizard
        print("Lizard eats Paper\nYou lose!")
    elif ai_choice == "Spock":
        #paper vs spock
        print("Paper disproves Spock\nYou win!")
    else:
        print("Sorry there was a problem somewhere. Please restart.")
        main()

#if player scissors
def player_scissors():
    if ai_choice == "Rock":
        #scissors vs rock
        print("Rock crushes Scissors\nYou lose!")
    elif ai_choice == "Paper":
        #scissors vs paper
        print("Scissors Cuts Paper\nYou win!")
    elif ai_choice == "Scissors":
        #scissors vs scissors
        print("Scissors Vs Scisors\nIt's a Tie!")
    elif ai_choice == "Lizard":
        #scissors vs lizard
        print("Scissors decapitates Lizard\nYou win!")
    elif ai_choice == "Spock":
        #scissors vs spock
        print("Spock smashes Scissors\nYou lose!")
    else:
        print("Sorry there was a problem somewhere. Please restart.")
        main()

#if player lizard
def player_lizard():
    if ai_choice == "Rock":
        #lizard vs rock
        print("Rock crushes Lizard\nYou lose!")
    elif ai_choice == "Paper":
        #lizard vs paper
        print("Lizard eats Paper\nYou win!")
    elif ai_choice == "Scissors":
        #lizard vs scissors
        print("Scissors decapitates Lizard\nYou Lose!")
    elif ai_choice == "Lizard":
        #lizard vs lizard
        print("Lizard Vs Lizard\nIt's a Tie!")
    elif ai_choice == "Spock":
        #lizard vs spock
        print("Lizard poisons Spock\nYou win!")
    else:
        print("Sorry there was a problem somewhere. Please restart.")
        main()

#if player spock
def player_spock():
    if ai_choice == "Rock":
        #spock vs rock
        print("Spock vaproizes Rock\nYou win!")
    elif ai_choice == "Paper":
        #spock vs paper
        print("Paper disproves Spock\nYou lose!")
    elif ai_choice == "Scissors":
        #spock vs scissors
        print("Spock smashes Scissors\nYou win!")
    elif ai_choice == "Lizard":
        #spock vs lizard
        print("Lizard poisons Spock\nYou lose!")
    elif ai_choice == "Spock":
        #spock vs spock
        print("Spock Vs Spock\nIt's a Tie!")
    else:
        print("Sorry there was a problem somewhere. Please restart.")
        main()

#game play
def main():
    #Test print(ai_choice + "from main test")
    get_ai_choice()
    # add quit condition
    print("Press 'q' to quit at any time\n")
    get_player_choice()
    get_play_again()

#start
main()