import tkinter as tk
import theme
from .logic import TicTacToeEngine


class TicTacToeWindow(tk.Toplevel):
    def __init__(self, parent, vs_bot=True):
        super().__init__(parent)
        self.title("Tic-Tac-Toe - CanerixClassicGames")
        self.configure(bg=theme.BG_TEAL, padx=14, pady=12)
        self.resizable(False, False)

        self.engine = TicTacToeEngine(vs_bot=vs_bot)

        top_bar = tk.Frame(self, bg=theme.SURFACE_GRAY, relief="raised", bd=2, padx=8, pady=4)
        top_bar.pack(fill="x", pady=(0, 10))

        self.mode_var = tk.StringVar(value="bot" if vs_bot else "pvp")
        tk.Radiobutton(
            top_bar, text="vs Bot", variable=self.mode_var, value="bot",
            command=self.change_mode, bg=theme.SURFACE_GRAY, font=("Courier", 10)
        ).pack(side="left", padx=4)
        tk.Radiobutton(
            top_bar, text="PvP", variable=self.mode_var, value="pvp",
            command=self.change_mode, bg=theme.SURFACE_GRAY, font=("Courier", 10)
        ).pack(side="left", padx=4)

        tk.Button(
            top_bar, text="New Game", command=self.reset_board,
            bg=theme.SURFACE_GRAY, relief="raised", bd=2, font=("Courier", 9, "bold"), padx=6
        ).pack(side="right")

        self.status_label = tk.Label(
            self, text="Turn: X", bg=theme.PRIMARY_NAVY, fg=theme.TEXT_WHITE,
            font=("Courier", 11, "bold"), pady=5, relief="raised", bd=2
        )
        self.status_label.pack(fill="x", pady=(0, 10))

        grid_frame = tk.Frame(self, bg=theme.SURFACE_GRAY, relief="sunken", bd=3, padx=6, pady=6)
        grid_frame.pack()

        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                grid_frame,
                text=" ",
                width=4,
                height=2,
                font=("Courier", 20, "bold"),
                bg=theme.SURFACE_GRAY,
                activebackground=theme.SURFACE_LIGHT,
                relief="raised",
                bd=3,
                command=lambda idx=i: self.on_click(idx),
            )
            btn.grid(row=i // 3, column=i % 3, padx=3, pady=3)
            self.buttons.append(btn)

    def change_mode(self):
        self.engine.vs_bot = self.mode_var.get() == "bot"
        self.reset_board()

    def reset_board(self):
        self.engine.reset()
        self.refresh()

    def on_click(self, idx):
        if self.engine.make_move(idx):
            self.refresh()
            if self.engine.vs_bot and not self.engine.winner and not self.engine.draw:
                self.after(180, self.do_bot_turn)

    def do_bot_turn(self):
        self.engine.bot_move()
        self.refresh()

    def refresh(self):
        for i, val in enumerate(self.engine.board):
            fg = theme.PRIMARY_NAVY if val == "X" else theme.ACCENT_RED
            self.buttons[i].config(text=val, fg=fg)

        if self.engine.winner:
            self.status_label.config(text=f"Winner: {self.engine.winner}!")
        elif self.engine.draw:
            self.status_label.config(text="It's a Draw!")
        else:
            self.status_label.config(text=f"Turn: {self.engine.turn}")


def launch(parent):
    TicTacToeWindow(parent)
