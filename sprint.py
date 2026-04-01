import tkinter as tk

from gui import SolitaireGUI

# AI NOTE: LLM assistance was used as guidance for key components in this program, including the overall structure of the PegBoard class, 
# the TriangleBoard class along with its unique direction requirements, autoplay, and GUI design.

def main():
    root = tk.Tk()
    app = SolitaireGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()