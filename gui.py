import tkinter as tk
from tkinter import ttk, messagebox

from renderer import BoardRenderer
from boards import create_board
from controllers import ManualGame, AutoGame


class SolitaireGUI:
    CELL_SIZE = 45
    PEG_RADIUS = 12

    def __init__(self, root):
        self.root = root
        self.root.title("Solitaire Board Selector")
        self.root.geometry("800x650")

        self.board_type_var = tk.StringVar(value="english")
        self.board_size_var = tk.IntVar(value=7)

        self.board = None
        self.manual_game = None
        self.auto_game = None

        self.selected = None
        self.autoplay_running = False
        self.autoplay_delay = 250

        self.build_widgets()
        self.renderer = BoardRenderer(self.canvas, self.CELL_SIZE, self.PEG_RADIUS)
        self.start_new_game()

    def build_widgets(self):
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill="both", expand=True)

        controls_frame = ttk.Frame(main_frame)
        controls_frame.pack(fill="x", pady=(0, 15))

        type_frame = ttk.LabelFrame(controls_frame, text="Board Type", padding=10)
        type_frame.grid(row=0, column=0, padx=(0, 20), sticky="nw")

        ttk.Radiobutton(type_frame, text="English", variable=self.board_type_var, value="english").pack(anchor="w")
        ttk.Radiobutton(type_frame, text="Triangle", variable=self.board_type_var, value="triangle").pack(anchor="w")
        ttk.Radiobutton(type_frame, text="Diamond", variable=self.board_type_var, value="diamond").pack(anchor="w")

        size_frame = ttk.LabelFrame(controls_frame, text="Board Size", padding=10)
        size_frame.grid(row=0, column=1, padx=(0, 20), sticky="nw")

        self.size_spinbox = tk.Spinbox(
            size_frame,
            from_=5,
            to=9,
            increment=2,
            textvariable=self.board_size_var,
            width=5
        )
        self.size_spinbox.pack()

        button_frame = ttk.Frame(controls_frame)
        button_frame.grid(row=0, column=2, sticky="ne")

        ttk.Button(button_frame, text="New Game", command=self.start_new_game).pack()
        ttk.Button(button_frame, text="Autoplay", command=self.start_autoplay).pack(pady=(8, 0))

        self.status_label = ttk.Label(main_frame, text="")
        self.status_label.pack(pady=(0, 10))

        self.canvas = tk.Canvas(main_frame, bg="white", width=700, height=500)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        ttk.Button(
            button_frame,
            text="Randomize",
            command=self.randomize_board
        ).pack(pady=(8, 0))

    def start_new_game(self):
        try:
            self.autoplay_running = False
            board_type = self.board_type_var.get()
            board_size = int(self.board_size_var.get())

            self.board = create_board(board_type, board_size)
            self.manual_game = ManualGame(self.board)
            self.auto_game = AutoGame(self.board)

            self.selected = None
            self.draw_board()

            self.status_label.config(
                text=f"Board Type: {board_type.title()} | Board Size: {board_size}"
            )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def draw_board(self):
        self.renderer.draw_board(self.board.layout, self.selected)

    def get_cell_from_click(self, x, y):
        return self.renderer.get_cell_from_click(self.board.layout, x, y)
    
    def on_canvas_click(self, event):
        if self.autoplay_running:
            return

        clicked = self.get_cell_from_click(event.x, event.y)
        if clicked is None:
            return

        r, c = clicked
        value = self.board.get_cell(r, c)

        if self.selected is None:
            if value == 1:
                self.selected = (r, c)
                self.draw_board()
            return

        if self.selected == (r, c):
            self.selected = None
            self.draw_board()
            return

        if value == 1:
            self.selected = (r, c)
            self.draw_board()
            return

        if self.manual_game.try_move(self.selected, clicked):
            self.selected = None
            self.draw_board()
            self.check_game_over()
        else:
            self.selected = None
            self.draw_board()

    def start_autoplay(self):
        if self.autoplay_running:
            return

        self.selected = None
        self.autoplay_running = True
        self.run_autoplay()

    def run_autoplay(self):
        if not self.autoplay_running:
            return

        moved = self.auto_game.make_random_move()

        if not moved:
            self.autoplay_running = False
            self.draw_board()
            self.check_game_over()
            return

        self.draw_board()
        self.root.after(self.autoplay_delay, self.run_autoplay)

    def check_game_over(self):
        if not self.manual_game.is_game_over():
            return

        result, pegs_left = self.manual_game.get_game_result()

        if result == "win":
            messagebox.showinfo("Game Over", "You win! Only one peg remains.")
        else:
            messagebox.showinfo(
                "Game Over",
                f"No valid moves remain. You lose with {pegs_left} pegs left."
            )
    
    def randomize_board(self):
        if self.autoplay_running:
            return

        if self.manual_game is None:
            return

        self.selected = None

        success = self.manual_game.randomize_state(max_attempts=200)

        self.draw_board()

        if not success:
            messagebox.showwarning(
                "Randomize",
                "Could not generate another playable board with the same number of pegs."
            )
