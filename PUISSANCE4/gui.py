import tkinter as tk
from tkinter import messagebox
import time  # ← Import pour le timer précis
from game import Board
from player import HumanPlayer, AIPlayer

class ConnectFourGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect Four")
        self.board = Board()
        self.human = HumanPlayer(1)
        difficulty = self.ask_difficulty()
        self.ai = AIPlayer(2, difficulty)
        self.current_player = self.human

        self.buttons = []
        self.create_widgets()

        # Timer setup
        self.time_limit = 30
        self.time_left = self.time_limit
        self.timer_running = False
        self.last_tick = None
        self.timer_label = tk.Label(self.root, text=f"Time Left: {self.time_left}s")
        self.timer_label.grid(row=2, column=0, columnspan=7)
        self.reset_timer()

    def create_widgets(self):
        for c in range(self.board.columns):
            button = tk.Button(self.root, text=f"Col {c+1}", command=lambda c=c: self.make_move(c), width=10, height=2)
            button.grid(row=0, column=c)
            self.buttons.append(button)

        self.canvas = tk.Canvas(self.root, width=700, height=600)
        self.canvas.grid(row=1, column=0, columnspan=7)
        self.update_board()

    def update_board(self):
        self.canvas.delete("all")
        for r in range(self.board.rows):
            for c in range(self.board.columns):
                color = "white"
                if self.board.board[r][c] == 1:
                    color = "red"
                elif self.board.board[r][c] == 2:
                    color = "yellow"
                x = c * 100 + 50
                y = r * 100 + 50
                self.canvas.create_oval(x - 40, y - 40, x + 40, y + 40, fill=color)
        self.check_game_over()

    def check_game_over(self):
        if self.board.is_full():
            self.show_draw()
        elif self.board.check_winner(1):
            self.show_winner(1)
        elif self.board.check_winner(2):
            self.show_winner(2)

    def make_move(self, column):
        if not self.board.is_valid_move(column) or self.current_player != self.human:
            return
        self.board.make_move(column, self.human.player_number)
        self.update_board()

        if self.board.check_winner(self.human.player_number):
            self.show_winner(self.human.player_number)
            return

        if self.board.is_full():
            self.show_draw()
            return

        self.current_player = self.ai
        self.stop_timer()
        self.root.after(100, self.ai_move)

    def ai_move(self):
        move = self.ai.get_move(self.board)
        self.board.make_move(move, self.ai.player_number)
        self.update_board()

        if self.board.check_winner(self.ai.player_number):
            self.show_winner(self.ai.player_number)
            return

        if self.board.is_full():
            self.show_draw()
            return

        self.current_player = self.human
        self.reset_timer()

    def show_winner(self, player):
        winner = "Player 1 (Red)" if player == 1 else "AI (Yellow)"
        messagebox.showinfo("Game Over", f"{winner} wins!")
        self.reset_game()

    def show_draw(self):
        messagebox.showinfo("Game Over", "It's a draw!")
        self.reset_game()

    def reset_game(self):
        self.board = Board()
        self.update_board()
        self.current_player = self.human
        self.reset_timer()

    def ask_difficulty(self):
        difficulty_window = tk.Toplevel(self.root)
        difficulty_window.title("Choose Difficulty")
        var = tk.StringVar(value="medium")
        tk.Label(difficulty_window, text="Select difficulty level:").pack()
        tk.Radiobutton(difficulty_window, text="Easy", variable=var, value="easy").pack()
        tk.Radiobutton(difficulty_window, text="Medium", variable=var, value="medium").pack()
        tk.Radiobutton(difficulty_window, text="Hard", variable=var, value="hard").pack()
        tk.Button(difficulty_window, text="OK", command=difficulty_window.destroy).pack()
        difficulty_window.grab_set()
        self.root.wait_window(difficulty_window)
        return var.get()

    def reset_timer(self):
        self.stop_timer()
        self.time_left = self.time_limit
        self.last_tick = time.time()
        self.update_timer_label()
        self.timer_running = True
        self.root.after(200, self.countdown)

    def stop_timer(self):
        self.timer_running = False

    def countdown(self):
        if not self.timer_running:
            return

        now = time.time()
        elapsed = int(now - self.last_tick)
        if elapsed >= 1:
            self.time_left -= elapsed
            self.last_tick = now
            self.update_timer_label()

        if self.time_left <= 0:
            self.timer_running = False
            if self.current_player == self.human:
                messagebox.showinfo("Time's up!", "Player 1 took too long! Turn skipped.")
                self.current_player = self.ai
                self.root.after(100, self.ai_move)
        else:
            self.root.after(200, self.countdown)

    def update_timer_label(self):
        self.timer_label.config(text=f"Time Left: {max(self.time_left, 0)}s")

def main():
    root = tk.Tk()
    game = ConnectFourGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
