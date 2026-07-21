import random
while True:
    user_action=input("Enter your choice[ROCK],[PAPER] or [SCISSORS]:  ")
    possible_actions=["rock","paper","scissors"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose{user_action},computer chose {computer_action}.\n")
    if user_action == computer_action:
        print(f"If both players selected same option. Its a tie!")
    elif user_action == "rock":
        if computer_action == "sciccors":
            print("Rock smashes Sciccors!You Win \n")
        else:
            print("Paper covers rock!You lose")
    elif user_action == "paper":
        if computer_action == "rock":
                  print("Paper covers rock!You win")
        else:
                  print("Scissors cuts Paper! You lose")
                  

    elif user_action == "sciccors":
        if computer_action == "Paper":
             print("Scissors cuts Paper! You win")
             print("Rock smashes Sciccors!You lose")

    play_again = input("Play again?[Yes/no]")
    if play_again != "Yes":
         break

             
                  