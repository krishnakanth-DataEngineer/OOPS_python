import random


class Die:
    def __init__(self):
        self._value = None
    
    @property
    def value(self):
        return self._value
    
    def roll(self):
        new_value = random.randint(1,6)
        self._value = new_value
        return new_value


class Player:
    def __init__(self, die, is_computer=False):
        self._die=die
        self._is_computer=is_computer
        self._counter=10
    
    @property
    def die(self):
        return self._die
    
    @property
    def is_computer(self):
        return self._is_computer
    
    @property
    def counter(self):
        return self._counter
    
    def increment_counter(self):
        self._counter += 1

    def decrement_counter(self):
        self._counter -= 1

    def roll_die(self):
        return self._die.roll()


class DiceGame:
    def __init__(self, player, computer):
        self._player=player
        self._computer=computer
    
    def play(self):
        print("\n=========================")
        print("welcome to the dice game!")
        print("=========================")
        while True:
            self.play_round()
            if self.check_game_over():
                break

    def check_game_over(self):
        if self._player.counter <= 0:
            self.show_game_over("you")
            return True
        elif self._computer.counter <= 0:
            self.show_game_over("the computer")
            return True
        else:
            return False
    
    def show_game_over(self, winner):
        print("\n=========================")
        print(f"GAME OVER!")
        print("=========================")
        print(f"{winner} wins the game!")
        print("=========================\n")

    def play_round(self):
        #welcome the player to the round
        self.print_round_welcome()
        
        #roll the die for both the player and the computer
        player_value = self._player.roll_die()
        computer_value = self._computer.roll_die()

        #display the values rolled
        self.show_dice(player_value, computer_value)

        #determine the winner of the round
        if player_value > computer_value:
            print("\nyou win this round!")
            self.update_counters(self._player, self._computer)
            
        elif computer_value > player_value:
            print("\nthe computer wins this round!")
            self.update_counters(self._computer, self._player)
            
        else:
            print("\n this round is a tie!")

        #display the current scores
        self.show_counters()
    
    def print_round_welcome(self):
        print("\n____ new round ____")
        input("press any key to roll the die...")
    
    def show_dice(self, player_value, computer_value):
        print(f"\nyou rolled a {player_value}")
        print(f"the computer rolled a {computer_value}\n")

    def update_counters(self, winner, loser):
        winner.decrement_counter()
        loser.increment_counter()
    
    def show_counters(self):
        print(f"\nyour score: {self._player.counter}")
        print(f"computer score: {self._computer.counter}\n")


player_die= Die()
computer_die = Die()

my_player = Player(player_die, is_computer=False)
my_computer = Player(computer_die, is_computer=True)

game = DiceGame(my_player, my_computer)

#start the game
game.play()