# CanerixClassicGames

A modular collection of classic arcade games built for Linux in Python, featuring both **Terminal (`curses`)** and **GUI (`tkinter`)** versions styled with a classic Windows 95 color palette.

---

## 🎮 Included Games

| Game | Folder | Modes | Description |
| :--- | :--- | :--- | :--- |
| **Ping** | `games/ping` | `vs Bot`, `PvP` | Classic two-paddle arcade rally with AI tracking and 2-player local support. |
| **Tic-Tac-Toe** | `games/tictactoe` | `vs Bot`, `PvP` | 3×3 strategy grid featuring a win/block bot and 2-player mode. |
| **Slither** | `games/slither` | `Single Player` | Grid-based snake game with wrap-free wall boundaries and score tracking. |
| **ByteMunch** | `games/bytemunch` | `Single Player` | Maze data-bit chaser starring a **CPU chip**, **side-to-side warp tunnels**, antivirus power nodes, and **Computer Virus** enemies. |

---

## ✨ Features

- **Dual Interface:** Every game can be played in a desktop window (`tkinter`) or directly inside a Linux terminal (`curses`).
- **Central Launchers:** Launch any game from `main_gui.py` or `main_cli.py`, or run individual game modules standalone.
- **Shared Game Engines:** Each game separates core physics/rules (`logic.py`) from rendering (`*_gui.py` and `*_cli.py`).
- **Unified Color Theme:** Styled via a single `theme.py` file using classic Windows 95 colors (`#008080` teal, `#C0C0C0` silver-gray, and `#000080` navy).
- **Zero Third-Party Dependencies:** Built entirely with Python's standard library.

---

## 📁 Project Structure

```text
CanerixClassicGames/
├── main_gui.py                 # Central GUI launcher
├── main_cli.py                 # Central terminal launcher
├── theme.py                    # Shared Windows 95 color palette
├── README.md
└── games/
    ├── ping/
    │   ├── logic.py            # Shared Ping physics & Bot AI
    │   ├── ping_gui.py         # Tkinter GUI version
    │   └── ping_cli.py         # Curses terminal version
    ├── tictactoe/
    │   ├── logic.py            # Shared board state & Bot AI
    │   ├── tictactoe_gui.py
    │   └── tictactoe_cli.py
    ├── slither/
    │   ├── logic.py            # Shared grid & collision logic
    │   ├── slither_gui.py
    │   └── slither_cli.py
    └── bytemunch/
        ├── logic.py            # Maze, warp tunnels, & Virus AI
        ├── bytemunch_gui.py
        └── bytemunch_cli.py
```

---

## 🚀 Installation & Requirements

Requires **Python 3.8+** on Linux.

On Debian/Ubuntu-based distributions, ensure `python3-tk` is installed for the GUI launcher:

```bash
sudo apt update
sudo apt install python3 python3-tk
```

Clone the repository:

```bash
git clone https://github.com<your-username>/CanerixClassicGames.git
cd CanerixClassicGames
```

---

## 🕹️ Usage

### Central Launchers
- **GUI Launcher:**
  ```bash
  python3 main_gui.py
  ```
- **Terminal Launcher:**
  ```bash
  python3 main_cli.py
  ```

### Run Individual Terminal Games Directly
```bash
# Ping (vs Bot by default, or pass --pvp for 2 players)
python3 -m games.ping.ping_cli
python3 -m games.ping.ping_cli --pvp

# Tic-Tac-Toe (vs Bot by default, or pass --pvp for 2 players)
python3 -m games.tictactoe.tictactoe_cli
python3 -m games.tictactoe.tictactoe_cli --pvp

# Slither
python3 -m games.slither.slither_cli

# ByteMunch
python3 -m games.bytemunch.bytemunch_cli
```

---

## ⌨️ Controls

| Game | Controls |
| :--- | :--- |
| **Ping** | **Player 1:** `W` / `S` &nbsp;•&nbsp; **Player 2:** `Up` / `Down` Arrows &nbsp;•&nbsp; **CLI Toggle Mode:** `M` &nbsp;•&nbsp; **Quit:** `Q` |
| **Tic-Tac-Toe** | **GUI:** Mouse Click &nbsp;•&nbsp; **CLI:** `Arrow Keys` + `Enter`/`Space` &nbsp;•&nbsp; **Reset:** `R` &nbsp;•&nbsp; **Quit:** `Q` |
| **Slither** | **Move:** `Arrow Keys` or `W/A/S/D` &nbsp;•&nbsp; **Restart:** `R` &nbsp;•&nbsp; **Quit:** `Q` |
| **ByteMunch** | **Move CPU:** `Arrow Keys` or `W/A/S/D` &nbsp;•&nbsp; **Restart:** `R` &nbsp;•&nbsp; **Quit:** `Q` |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
