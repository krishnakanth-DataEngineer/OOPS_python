import random
from move import Move

class Player:
    player_marker = 'X'
    computer_maker = 'O'
    def __init__(self, is_human=True):
        self._is_human = is_human

        if self._is_human:
            self._symbol = Player.player_marker
        else:
            self._symbol =  Player.computer_maker
    
    @property
    def is_human(self):
        return self._is_human
    
    @property
    def symbol(self):
        return self._symbol
    
    def get_move(self):
        if self._is_human:
            return self.get_human_move()
        else:
            return self.get_computer_move()
    
    def get_human_move(self):
        while True:
            user_input=int(input("Enter your move (1-9): "))
            move=Move(user_input)
            if move.is_valid():
                break
            else:
                print("Invalid move. Please enter a number between 1 and 9.")
        return move
    
    def get_computer_move(self):
        random_choice = random.choice(range(1, 10))
        move = Move(random_choice)
        print(f"Computer chooses: {random_choice}") 
        return move