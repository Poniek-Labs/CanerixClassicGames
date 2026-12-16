# CanerixClassicGames

A modular Linux arcade collection in Python with both Terminal (`curses`) and GUI (`tkinter`) versions, unified by `theme.py`.

## Included Games
1. **Ping** (`games/ping`): Classic paddle game with **vs Bot** and **PvP** modes.
2. **Tic-Tac-Toe** (`games/tictactoe`): Grid strategy game with **vs Bot** and **PvP** modes.
3. **Slither** (`games/slither`): Classic grid snake game with score tracking.
4. **ByteMunch** (`games/bytemunch`): Maze pellet chaser featuring a **CPU chip icon**, **left/right wrap-around warp tunnels**, and **Computer Virus** enemies.

## Running
- **GUI Launcher:** `python3 main_gui.py`
- **Terminal Launcher:** `python3 main_cli.py`
- **Direct CLI Games:**
  - `python3 -m games.ping.ping_cli` (add `--pvp` for 2 players)
  - `python3 -m games.tictactoe.tictactoe_cli` (add `--pvp` for 2 players)
  - `python3 -m games.slither.slither_cli`
  - `python3 -m games.bytemunch.bytemunch_cli`
