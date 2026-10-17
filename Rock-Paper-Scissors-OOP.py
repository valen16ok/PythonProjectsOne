import random

class Player:
    def __init__(self, name):
        self.name = name


class HumanPlayer(Player):
    def choose_move(self):
        while True:
            move = input("Make your move (R, P or S): \n").upper().strip()
            if move in ['R','P','S']:
                return move
            else:
                print("Invalid choice. Please enter R, P or S")

class ComputerPlayer(Player):
    def choose_move(self):
        options = ['R','P','S']
        choice = random.choice(options)
        return choice

class Game:
    def __init__(self, human_player, computer_player):
        self.human_player = human_player
        self.computer_player = computer_player
        self.draws = 0
        self.wins = 0
        self.losses = 0
        self.moves = 0

    def record_result(self,result):
        if result == "Draw":
            self.draws += 1
        elif result == "Human wins":
            self.wins += 1
        else:
            self.losses += 1
        self.moves += 1

    def game_flow(self):
        while True:
            human_move = self.human_player.choose_move()
            computer_move = self.computer_player.choose_move()
            result = self.decide_winner(human_move, computer_move)
            self.record_result(result)
            print(f"Draws- {self.draws}, Wins - {self.wins}, Losses - {self.losses}.\n"
                  f"{self.human_player.name} chose {human_move},computer chose {computer_move}\n")
            while True:
                question = input("Press c to continue, q to quit: \n").upper().strip()
                if question == "C":
                    break
                elif question == "Q":
                    if self.wins > self.losses:
                        print(f"{self.human_player.name} wins.")
                    elif self.wins < self.losses:
                        print(f"{self.human_player.name} loses.")
                    else:
                        print("Draw")
                    print(f"Result: Draws- {self.draws},\n"
                          f" Wins - {self.wins},\n"
                          f" Losses - {self.losses},\n"
                          f"Rounds played - {self.moves}")
                    return
                else:
                    print("Invalid input.")

    def decide_winner(self, human_move,computer_move):
        deciding_dict = {'R':'S', 'P':'R' , 'S':'P'}
        if human_move == computer_move:
            return "Draw"
        elif deciding_dict[human_move] == computer_move:
            return "Human wins"
        else:
            return "Computer wins"

me = HumanPlayer("valen16ok")
cpu = ComputerPlayer("Computer")
game = Game(me, cpu)
game.game_flow()