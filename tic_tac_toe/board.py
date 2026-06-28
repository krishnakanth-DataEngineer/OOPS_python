from player import Player
from move import Move
class Board:

    EMPTY = 0

    def __init__(self):
        self.board =[[0,0,0],
                     [0,0,0],
                     [0,0,0]]
    
    def print_board(self):
        print("\n positions of the board are as follows:")
        print()
        self.print_board_with_positions()
        print("\n current state of the board is as follows:")
        print()
        for row in self.board:
            print("|", end="")
            for cell in row:
                if cell == Board.EMPTY:
                    print("   |", end="")
                else:
                    print(f" {cell} |", end="")
            print()
        print()

    def print_board_with_positions(self):
        print("| 1 | 2 | 3 |\n| 4 | 5 | 6 |\n| 7 | 8 | 9 |")

    def submit_move(self, move, player):
        row = move.get_row()
        col = move.get_col()
        if self.board[row][col] == Board.EMPTY:
            self.board[row][col] = player.symbol
        else:
            print("Invalid move. Cell is already occupied.")

    def check_is_gameover(self, player, last_move):
        return (self.check_row(player, last_move) or
                self.check_col(player, last_move) or
                self.check_diagonal(player) or
                self.check_anti_diagonal(player))
    
    def check_row(self, player, last_move):
        row = last_move.get_row()
        for cell in self.board[row]:
            if cell != player.symbol:
                return False
        return True
    
    def check_col(self, player, last_move):
        col = last_move.get_col()
        for row in self.board:
            if row[col] != player.symbol:
                return False
        return True
    
    def check_diagonal(self, player):
        for i in range(3):
            if self.board[i][i] != player.symbol:
                return False
        return True
    
    def check_anti_diagonal(self, player):
        for i in range(3):
            if self.board[i][2 - i] != player.symbol:
                return False
        return True
    
    def check_is_tie(self):
        for row in self.board:
            for cell in row:
                if cell == Board.EMPTY:
                    return False
        return True
    
    def reset_board(self):
        self.board = [[0, 0, 0],
                      [0, 0, 0],
                      [0, 0, 0]]     