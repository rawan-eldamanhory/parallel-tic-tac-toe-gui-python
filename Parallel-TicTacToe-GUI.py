import multiprocessing
import random
import tkinter as tk
from tkinter import messagebox

class TicTacToeGUI:
    def __init__(self):
        self.board = [[" " for _ in range(3)] for _ in range(3)]

        self.root = tk.Tk()
        self.root.title("Tic-Tac-Toe")

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.buttons[i][j] = tk.Button(self.root, text=" ", font=("Helvetica", 24), width=5, height=2,
                                               command=lambda row=i, col=j: self.make_move(row, col))
                self.buttons[i][j].grid(row=i, column=j)

        self.current_player = "O"
        self.play_game()

    def print_board(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j]["text"] = self.board[i][j]

    def make_move(self, row, col):
        if self.board[row][col] == " ":
            self.board[row][col] = self.current_player
            self.print_board()

            if self.check_winner(self.current_player):
                self.show_result(f"{self.current_player} wins!")
            elif all(all(cell != " " for cell in row) for row in self.board):
                self.show_result("It's a tie!")
            else:
                self.current_player = "X" if self.current_player == "O" else "O"
                self.computer_move()

    def check_winner(self, player):
        # Check rows, columns, and diagonals
        for i in range(3):
            if all(cell == player for cell in self.board[i]) or all(self.board[j][i] == player for j in range(3)):
                return True
        return (self.board[0][0] == player and self.board[1][1] == player and self.board[2][2] == player) or \
               (self.board[0][2] == player and self.board[1][1] == player and self.board[2][0] == player)

    def evaluate_move_parallel(self, args):
        board, move = args
        new_board = self.evaluate_move(board, move, "X")
        return self.minimax(new_board, 0, False)

    def find_best_move(self):
        moves = [(i, j) for i in range(3) for j in range(3) if self.board[i][j] == " "]

        if not moves:
            return None

        pool = multiprocessing.Pool()
        results = pool.map(self.evaluate_move_parallel, [(self.board, move) for move in moves])
        pool.close()
        pool.join()

        best_move = moves[results.index(max(results))]
        return best_move

    def play_game(self):
        if self.current_player == "X":
            self.computer_move()

        self.root.mainloop()

    def computer_move(self):
        best_move = self.find_best_move()
        if best_move:
            self.make_move(*best_move)

    def show_result(self, message):
        result_window = tk.Toplevel(self.root)
        result_window.title("Game Result")

        result_label = tk.Label(result_window, text=message, font=("Helvetica", 16))
        result_label.pack(pady=20)

        ok_button = tk.Button(result_window, text="OK", font=("Helvetica", 12), command=self.exit_game)
        ok_button.pack()

    def exit_game(self):
        self.root.destroy()

if __name__ == "__main__":
    TicTacToeGUI()
