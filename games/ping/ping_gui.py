import tkinter as tk
import theme
from .logic import PingEngine


class PingWindow(tk.Toplevel):
    def __init__(self, parent, vs_bot=True):
        super().__init__(parent)
        mode_label = "1P vs Bot" if vs_bot else "2P PvP"
        self.title(f"Ping ({mode_label}) - CanerixClassicGames")
        self.configure(bg=theme.BG_TEAL, padx=12, pady=10)
        self.resizable(False, False)

        top_bar = tk.Frame(self, bg=theme.SURFACE_GRAY, relief="raised", bd=2, padx=8, pady=4)
        top_bar.pack(fill="x", pady=(0, 8))

        self.mode_var = tk.StringVar(value="bot" if vs_bot else "pvp")
        tk.Label(
            top_bar,
            text="Mode:",
            bg=theme.SURFACE_GRAY,
            fg=theme.TEXT_BLACK,
            font=("Courier", 10, "bold"),
        ).pack(side="left", padx=(2, 4))

        tk.Radiobutton(
            top_bar,
            text="vs Bot",
            variable=self.mode_var,
            value="bot",
            command=self.change_mode,
            bg=theme.SURFACE_GRAY,
            activebackground=theme.SURFACE_GRAY,
            font=("Courier", 10),
        ).pack(side="left", padx=4)

        tk.Radiobutton(
            top_bar,
            text="PvP",
            variable=self.mode_var,
            value="pvp",
            command=self.change_mode,
            bg=theme.SURFACE_GRAY,
            activebackground=theme.SURFACE_GRAY,
            font=("Courier", 10),
        ).pack(side="left", padx=4)

        tk.Button(
            top_bar,
            text="Reset Score",
            command=self.reset_game,
            bg=theme.SURFACE_GRAY,
            relief="raised",
            bd=2,
            font=("Courier", 9, "bold"),
            padx=8,
        ).pack(side="right", padx=2)

        canvas_frame = tk.Frame(self, bg=theme.SURFACE_GRAY, relief="sunken", bd=3)
        canvas_frame.pack()

        self.engine = PingEngine(
            width=600, height=400, paddle_h=80, speed_x=5, speed_y=4, vs_bot=vs_bot
        )
        self.canvas = tk.Canvas(
            canvas_frame, width=600, height=400, bg=theme.SURFACE_GRAY, highlightthickness=0
        )
        self.canvas.pack()

        self.hint_label = tk.Label(
            self,
            text=self.get_hint_text(),
            bg=theme.BG_TEAL,
            fg=theme.TEXT_WHITE,
            font=("Courier", 9, "bold"),
        )
        self.hint_label.pack(pady=(6, 0))

        self.keys = set()
        self.bind("<KeyPress>", lambda e: self.keys.add(e.keysym))
        self.bind("<KeyRelease>", lambda e: self.keys.discard(e.keysym))
        self.focus_set()

        self.loop()

    def get_hint_text(self):
        if self.engine.vs_bot:
            return "Player 1: W / S   |   Right Paddle: Bot"
        return "Player 1: W / S   |   Player 2: Up / Down Arrows"

    def change_mode(self):
        self.engine.vs_bot = self.mode_var.get() == "bot"
        self.hint_label.config(text=self.get_hint_text())
        self.reset_game()
        self.focus_set()

    def reset_game(self):
        self.engine.left_score = 0
        self.engine.right_score = 0
        self.engine.left_y = 160
        self.engine.right_y = 160
        self.engine.reset_ball()
        self.focus_set()

    def loop(self):
        if not self.winfo_exists():
            return

        if "w" in self.keys and self.engine.left_y > 0:
            self.engine.left_y -= 7
        if "s" in self.keys and self.engine.left_y < 400 - self.engine.paddle_h:
            self.engine.left_y += 7

        if self.engine.vs_bot:
            self.engine.update_bot(min_y=0, max_y=400 - self.engine.paddle_h)
        else:
            if "Up" in self.keys and self.engine.right_y > 0:
                self.engine.right_y -= 7
            if "Down" in self.keys and self.engine.right_y < 400 - self.engine.paddle_h:
                self.engine.right_y += 7

        self.engine.step(left_x=25, right_x=575, wall_margin=10)
        self.draw()
        self.after(16, self.loop)

    def draw(self):
        self.canvas.delete("all")
        self.canvas.create_line(300, 0, 300, 400, fill=theme.BORDER_DARK, width=2, dash=(6, 6))

        self.canvas.create_rectangle(
            220, 12, 280, 48, fill=theme.TEXT_WHITE, outline=theme.BORDER_DARK, width=2
        )
        self.canvas.create_rectangle(
            320, 12, 380, 48, fill=theme.TEXT_WHITE, outline=theme.BORDER_DARK, width=2
        )

        self.canvas.create_text(
            250, 30, text=str(self.engine.left_score), fill=theme.PRIMARY_NAVY, font=("Courier", 20, "bold")
        )
        self.canvas.create_text(
            350, 30, text=str(self.engine.right_score), fill=theme.PRIMARY_NAVY, font=("Courier", 20, "bold")
        )

        self.canvas.create_rectangle(
            15, self.engine.left_y, 25, self.engine.left_y + self.engine.paddle_h,
            fill=theme.PRIMARY_NAVY, outline=theme.TEXT_WHITE
        )
        self.canvas.create_rectangle(
            575, self.engine.right_y, 585, self.engine.right_y + self.engine.paddle_h,
            fill=theme.PRIMARY_NAVY, outline=theme.TEXT_WHITE
        )
        self.canvas.create_oval(
            self.engine.ball_x - 8, self.engine.ball_y - 8,
            self.engine.ball_x + 8, self.engine.ball_y + 8,
            fill=theme.PRIMARY_NAVY, outline=theme.TEXT_WHITE
        )


def launch(parent, vs_bot=True):
    PingWindow(parent, vs_bot=vs_bot)
