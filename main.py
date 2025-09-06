from tkinter import *

class TicTacToeGame:
    def __init__(self, window):
        self.window = window
        self.window.title("Anwar's Tic-Tac-Toe Game with a Twist")
        self.window.config(background="grey22", height=500, width=1000)
        self.center_window(self.window)

        self.turn = 1
        self.score_1 = 0
        self.score_2 = 0

        self.best_move = []
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.box_texts = {}
        self.mode = None

        self.create_widgets()
        self.draw_grid()
        self.create_mode_popup()
    
    def create_mode_popup(self):
        self.score_1 = 0
        self.player1.config(text=f"Player 1.\nScore: {self.score_1}")

        self.score_2 = 0
        self.player2.config(text=f"Player 2.\nScore: {self.score_2}")

        self.change_mode.config(state='disabled')
        self.popup = Toplevel(self.window)
        self.popup.title("Choose Game Mode")
        self.popup.geometry("300x150")
        self.center_window(self.popup)
        self.popup.grab_set()  # Prevent interacting with main window

        label = Label(self.popup, text="Play against:", font=("Arial", 14))
        label.pack(pady=10)
        
        Button(self.popup, text="Human", width=15, command=lambda: self.bind_boxes(False)).pack(pady=5)
        Button(self.popup, text="Bot", width=15, command=lambda: self.bind_boxes(True)).pack(pady=5)

        
    def center_window(self, window):
        window.update_idletasks()
        width = window.winfo_width()
        height = window.winfo_height()
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        window.geometry(f"{width}x{height}+{x}+{y}")

    def create_widgets(self):

        self.canvas = Canvas(self.window, width=300, height=300, bg="#1e1e1e", highlightthickness=0)
        self.canvas.place(x=350, y=100)

        self.player1 = Label(self.window, text="Player 1\nScore: 0", font=("Helvetica", 20, "bold"),
                            bg="grey22", fg="#00FFAA", justify="center")
        self.player1.place(x=20, y=20)

        self.player2 = Label(self.window, text="Player 2\nScore: 0", font=("Helvetica", 20, "bold"),
                            bg="grey22", fg="#FF6F61", justify="center")
        self.player2.place(x=860, y=20)

        self.podium = Label(self.window, text="", font=("Helvetica", 24, "bold"),
                            bg="grey22", fg="white", justify="center")
        self.podium.place(x=400, y=50)

        self.retry_button = Button(self.window, text="↻ Play Again", command=self.retry,
                                font=("Helvetica", 14, "bold"),
                                activeforeground="white",
                                relief="flat", padx=10, pady=5, state=DISABLED)
        self.retry_button.place(x=430, y=420)

        self.change_mode = Button(self.window, text="Change Mode",bg="#333333", fg="white", font=("Helvetica", 14, "bold"),
                                activebackground="#555555", activeforeground="white",
                                relief="flat", padx=10, pady=5, command=self.create_mode_popup, state=DISABLED)
        self.change_mode.place(x=430, y=20)


    def draw_grid(self):
        box_width = 100
        box_height = 100
        font_color = "#FFFFFF"
        tile_color = "#292929"
        outline_color = "#555"

        for row in range(3):
            for col in range(3):
                x1 = col * box_width
                y1 = row * box_height
                x2 = x1 + box_width
                y2 = y1 + box_height
                box_tag = f"box_{row}_{col}"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=tile_color, outline=outline_color, width=2, tags=box_tag)
                text_id = self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2,
                                                text="", tags=box_tag,
                                                font=("Helvetica", 32, "bold"), fill=font_color)
                self.box_texts[box_tag] = text_id


    def bind_boxes(self, is_ai):
        self.popup.destroy()
        self.mode = is_ai
        if is_ai == True:
            for tag in self.box_texts:
                self.canvas.tag_bind(tag, "<Button-1>", lambda e, tag=tag: self.vs_ai(e, tag))
        else:
            for tag in self.box_texts:
                self.canvas.tag_bind(tag, "<Button-1>", lambda e, tag=tag: self.on_box_click(e, tag))

    def on_box_click(self, event, box_tag):
        text_id = self.box_texts[box_tag]
        _, row, col = box_tag.split("_")
        row, col = int(row), int(col)
        
        if self.board[row][col] != "":
            return  # Prevent overwriting moves

        if self.turn % 2 == 0:
            self.canvas.itemconfigure(text_id, text="⭕")
            self.board[row][col] = "O"
        else:
            self.canvas.itemconfigure(text_id, text="❌")
            self.board[row][col] = "X"


        self.turn += 1
        winner = self.check_winner()

        if winner:
            self.announce_winner(winner)

    def check_winner(self):
        for i in range(3):
            if all(self.board[i][j] == "X" for j in range(3)) or all(self.board[j][i] == "X" for j in range(3)):
                self.disable_board()
                return "player 1"
            if all(self.board[i][j] == "O" for j in range(3)) or all(self.board[j][i] == "O" for j in range(3)):
                self.disable_board()
                return "player 2"

        if all(self.board[j][j] == "X" for j in range(3)) or all(self.board[j][2-j] == "X" for j in range(3)):
            self.disable_board()
            return "player 1"

        if all(self.board[j][j] == "O" for j in range(3)) or all(self.board[j][2-j] == "O" for j in range(3)):
            self.disable_board()
            return "player 2"

        if all(self.board[i][j] != "" for i in range(3) for j in range(3)):
            self.retry_button.config(state="active")
            return "None"

        return None
    
    def vs_ai(self, event, box_tag):
        text_id = self.box_texts[box_tag]
        _, row, col = box_tag.split("_")
        row, col = int(row), int(col)
        
        if self.board[row][col] != "":
            return
        
        self.canvas.itemconfigure(text_id, text="❌")
        self.board[row][col] = "X"
        winner = self.check_winner()
        if winner:
            self.announce_winner(winner)
            return
        self.canvas.after(200, self.Ai_turn)

    def Ai_turn(self):
        best_score = float("-inf")
        move = None
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == "":
                    self.board[i][j] = "O"
                    score = self.minimax(self.board,False)
                    self.board[i][j] = ""
                    if score > best_score:
                            best_score = score
                            move = (i, j)
        if move:
            row, col = move
            tag = f"box_{row}_{col}"
            self.canvas.itemconfigure(self.box_texts[tag], text="⭕")
            self.board[row][col] = "O"
            winner = self.check_winner()
            if winner:
                self.announce_winner(winner)
                return
    
    def minimax(self, board, is_max):
        winner = self.is_terminated(board)
        if winner == "O":
            return 1
        elif winner == "X":
            return -1
        elif winner == "Draw":
            return 0
        if is_max:
            best_score = float("-inf")
            for i in range(3):
                for j in range(3):
                    if board[i][j] == "":
                        board[i][j] = "O"
                        score = self.minimax(board,False)
                        board[i][j] = ""
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(3):
                for j in range(3):
                    if board[i][j] == "":
                        board[i][j] = "X"
                        score = self.minimax(board,True)
                        board[i][j] = ""
                        best_score = min(score, best_score)
            return best_score
    
    def is_terminated(self, board):
        for i in range(3):
            if all(board[i][j] == "X" for j in range(3)) or all(board[j][i] == "X" for j in range(3)):
                return "X"
            if all(board[i][j] == "O" for j in range(3)) or all(board[j][i] == "O" for j in range(3)):
                return "O"

        if all(board[j][j] == "X" for j in range(3)) or all(board[j][2-j] == "X" for j in range(3)):
            return "X"

        if all(board[j][j] == "O" for j in range(3)) or all(board[j][2-j] == "O" for j in range(3)):
            return "O"

        if all(board[i][j] != "" for i in range(3) for j in range(3)):
            return "Draw"

        return None

    def disable_board(self):
        for tag in self.box_texts:
            self.canvas.tag_unbind(tag, "<Button-1>")
        self.change_mode.config(state='active')
        self.retry_button.config(state='active')

    def announce_winner(self, winner):
        self.podium.config(text=f"{winner} For the win.")

        if winner == "player 1":
            self.score_1 += 1
            self.player1.config(text=f"Player 1.\nScore: {self.score_1}")
        elif winner == "player 2":
            self.score_2 += 1
            self.player2.config(text=f"Player 2.\nScore: {self.score_2}")

    def retry(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for text_id in self.box_texts.values():
            self.canvas.itemconfigure(text_id, text="")

        self.bind_boxes(self.mode)
        self.podium.config(text="")
        self.retry_button.config(state=DISABLED)
        self.turn = 1

if __name__ == "__main__":
    root = Tk()
    game = TicTacToeGame(root)
    root.mainloop()
