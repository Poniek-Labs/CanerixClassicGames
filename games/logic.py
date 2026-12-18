import random


class TicTacToeEngine:
    WIN_LINES = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]

    def __init__(self, vs_bot=True):
        self.vs_bot = vs_bot
        self.reset()

    def reset(self):
        self.board = [" "] * 9
        self.turn = "X"
        self.winner = None
        self.draw = False

    def make_move(self, idx):
        if self.winner or self.draw or not (0 <= idx < 9) or self.board[idx] != " ":
            return False
        self.board[idx] = self.turn
        self._check_state()
        if not self.winner and not self.draw:
            self.turn = "O" if self.turn == "X" else "X"
        return True

    def bot_move(self):
        if not self.vs_bot or self.turn != "O" or self.winner or self.draw:
            return None
        empty = [i for i, v in enumerate(self.board) if v == " "]
        if not empty:
            return None

        for idx in empty:
            self.board[idx] = "O"
            if self._find_winner() == "O":
                self.board[idx] = " "
                self.make_move(idx)
                return idx
            self.board[idx] = " "

        for idx in empty:
            self.board[idx] = "X"
            if self._find_winner() == "X":
                self.board[idx] = " "
                self.make_move(idx)
                return idx
            self.board[idx] = " "

        for choice in [4, 0, 2, 6, 8]:
            if choice in empty:
                self.make_move(choice)
                return choice

        pick = random.choice(empty)
        self.make_move(pick)
        return pick

    def _find_winner(self):
        for a, b, c in self.WIN_LINES:
            if self.board[a] != " " and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    def _check_state(self):
        w = self._find_winner()
        if w:
            self.winner = w
        elif " " not in self.board:
            self.draw = True
