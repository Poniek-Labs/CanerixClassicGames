# CanerixClassicGames

A modular collection of classic arcade games built for Linux in Python (`tkinter`), styled with a classic Windows 95 color palette.

---

## Included Games

| Game | Folder | Modes | Description |
| :--- | :--- | :--- | :--- |
| **Ping** | `games/ping` | `vs Bot`, `PvP` | Classic two-paddle arcade rally with AI tracking and 2-player local support. |
| **Tic-Tac-Toe** | `games/tictactoe` | `vs Bot`, `PvP` | 3×3 strategy grid featuring a win/block bot and 2-player mode. |
| **Slither** | `games/slither` | `Single Player` | Grid-based snake game with wall boundaries and score tracking. |
| **ByteMunch** | `games/bytemunch` | `Single Player` | Maze data-bit chaser starring a **CPU chip**, **side-to-side warp tunnels**, antivirus power nodes, and **Computer Virus** enemies. |

---

## Features

- **Central GUI Launcher:** Open any game cleanly from `main_gui.py`.
- **Clean Architecture:** Each game separates core physics and rules (`logic.py`) from its `tkinter` interface (`*_gui.py`).
- **Unified Color Theme:** Styled via a single `theme.py` file using classic Windows 95 colors (`#008080` teal, `#C0C0C0` silver-gray, and `#000080` navy).
- **Zero Third-Party Dependencies:** Built entirely with Python's standard library.

---

## Project Structure

```text
CanerixClassicGames/
├── main_gui.py                 # Central GUI launcher
├── theme.py                    # Shared Windows 95 color palette
├── README.md
└── games/
    ├── ping/
    │   ├── logic.py            # Ping physics & Bot AI
    │   └── ping_gui.py         # Tkinter GUI window
    ├── tictactoe/
    │   ├── logic.py            # Board state & Bot AI
    │   └── tictactoe_gui.py
    ├── slither/
    │   ├── logic.py            # Grid movement & collision logic
    │   └── slither_gui.py
    └── bytemunch/
        ├── logic.py            # Maze, warp tunnels, & Virus AI
        └── bytemunch_gui.py
```

---

## Installation & Requirements
#### Note: CanerixClassicGames allready comes installed on all desktop versions of Poniek Labs Canerix Linux
Requires **Python 3.8+** and `tkinter` on Linux.

On Debian/Ubuntu-based distributions, install `python3-tk`:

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

## Usage

Launch the central game menu:

```bash
python3 main_gui.py
```

---

## Controls

| Game | Controls |
| :--- | :--- |
| **Ping** | **Player 1:** `W` / `S` &nbsp;•&nbsp; **Player 2:** `Up` / `Down` Arrows |
| **Tic-Tac-Toe** | **Place Mark:** Mouse Click |
| **Slither** | **Move:** `Arrow Keys` or `W/A/S/D` &nbsp;•&nbsp; **Restart:** `R` |
| **ByteMunch** | **Move CPU:** `Arrow Keys` or `W/A/S/D` &nbsp;•&nbsp; **Restart:** `R` |

---

## License

This project is open source and available under the [MIT License](LICENSE).
