import random
from random import randint

def computer_move():
    roll = randint(1, 100)
    if roll <= 33:
        computer_says = "R"
        return computer_says
    elif 34 <= roll <= 66:
        computer_says = "P"
        return computer_says
    else:
        computer_says = "S"
        return computer_says

def player_move():
    while True:
            move = input("Make your move (R, P, S or T(End Game)): ").upper().strip()
            if move in ['R','P','S']:
                return move
            elif move in ['T']:
                break
            print("Invalid choice. Please enter R, P or S")
    return move

wins = 0
losses = 0
draws = 0
moves = 0

def win_message():
    print(f"It's a win, you chose {player_choice} while computer chose {computer_choice}")
    print(f"Wins:{wins}, Losses:{losses}, Draws:{draws}")
    print(f"You have made {moves} moves")

def loss_message():
    print(f"It's a loss, you chose {player_choice} while computer chose {computer_choice}")
    print(f"Wins:{wins}, Losses:{losses}, Draws:{draws}")
    print(f"You have made {moves} moves")


while True:
    computer_choice = computer_move()
    player_choice = player_move()
    if computer_choice == player_choice:
        moves += 1
        draws +=  1
        print(f"It's a tie, you both chose {player_choice}")
        print(f"Wins:{wins}, Losses:{losses}, Draws:{draws}")
        print(f"You have made {moves} moves")
# If computer chooses rock
    elif computer_choice == 'R' and player_choice == 'P':
        moves += 1
        wins +=  1
        win_message()
    elif computer_choice == 'R' and player_choice == 'S':
        moves += 1
        losses +=  1
        loss_message()
# If computer chooses paper
    elif computer_choice == 'P' and player_choice == 'S':
        moves += 1
        wins +=  1
        win_message()
    elif computer_choice == 'P' and player_choice == 'R':
        moves += 1
        losses +=  1
        loss_message()
# If computer chooses scissors
    elif computer_choice == 'S' and player_choice == 'R':
        moves += 1
        wins +=  1
        win_message()
    elif computer_choice == 'S' and player_choice == 'P':
        moves += 1
        losses += 1
        loss_message()
    elif player_choice == 'T':
        break
    else:
        print("Unexpected Error")
print("End of Game")
print(f"Wins:{wins}, Losses:{losses}, Draws:{draws}")
print(f"You made {moves} moves")
