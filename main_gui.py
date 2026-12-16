import tkinter as tk
import theme
from games.ping import ping_gui
from games.tictactoe import tictactoe_gui
from games.slither import slither_gui
from games.bytemunch import bytemunch_gui


class CanerixClassicGames(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CanerixClassicGames")
        self.geometry("460x420")
        self.configure(bg=theme.BG_TEAL)
        self.resizable(False, False)

        tk.Label(
            self,
            text="CANERIX CLASSIC GAMES",
            font=("Courier", 16, "bold"),
            fg=theme.TEXT_WHITE,
            bg=theme.PRIMARY_NAVY,
            padx=18,
            pady=10,
            relief="raised",
            bd=2,
        ).pack(pady=(24, 18))

        btn_style = {
            "bg": theme.SURFACE_GRAY,
            "fg": theme.TEXT_BLACK,
            "activebackground": theme.SURFACE_LIGHT,
            "relief": "raised",
            "bd": 2,
            "font": ("Courier", 11, "bold"),
            "width": 30,
            "pady": 6,
        }

        games = [
            ("Ping - 1 Player (vs Bot)", lambda: ping_gui.launch(self, vs_bot=True)),
            ("Ping - 2 Players (PvP)", lambda: ping_gui.launch(self, vs_bot=False)),
            ("Tic-Tac-Toe", lambda: tictactoe_gui.launch(self)),
            ("Slither", lambda: slither_gui.launch(self)),
            ("ByteMunch", lambda: bytemunch_gui.launch(self)),
        ]

        for label, command in games:
            tk.Button(self, text=label, command=command, **btn_style).pack(pady=5)


if __name__ == "__main__":
    app = CanerixClassicGames()
    app.mainloop()
