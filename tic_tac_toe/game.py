from board import Board
from player import Player

class TicTacToeGame:
    
    def start_game(self):
        print("***********************")
        print("Welcome to Tic Tac Toe!")
        print("***********************")

        board = Board()
        player = Player(is_human=True)
        computer = Player(is_human=False)

        board.print_board()

        # ask the user if they want to play another game
        while True:
            #get move, check tie, check gameover
            while True:
                player_move = player.get_move()
                board.submit_move(player_move, player)
                board.print_board()
                if board.check_is_tie():
                    print("It's a tie! try again")
                    break
                elif board.check_is_gameover(player, player_move):
                    print("Congratulations! You win!")
                    break
                else:
                    computer_move = computer.get_move()
                    board.submit_move(computer_move, computer)
                    board.print_board()
                    if board.check_is_tie():
                        print("It's a tie! try again")
                    elif board.check_is_gameover(computer, computer_move):
                        print("Computer wins! Better luck next time.")
                        break
            play_again = input("Do you want to play again? (y/n): ")
            if play_again.lower() == 'n':
                print("Thanks for playing Tic Tac Toe!, come back soon")
                break
            elif play_again.lower() == 'y':
                self.start_new_round(board)
            else:
                print("Invalid input. but i assume you want to play again")
                self.start_new_round(board)
        
    def start_new_round(self, board):
        board.reset_board()
        board.print_board()
    
TicTacToeGame().start_game()