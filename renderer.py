class BoardRenderer:
    def __init__(self, canvas, cell_size=45, peg_radius=12):
        self.canvas = canvas
        self.cell_size = cell_size
        self.peg_radius = peg_radius

    def _get_geometry(self, layout):
        rows = len(layout)
        max_cols = max(len(row) for row in layout)

        board_width = max_cols * self.cell_size
        board_height = rows * self.cell_size

        canvas_width = int(self.canvas["width"])
        canvas_height = int(self.canvas["height"])

        start_x = (canvas_width - board_width) // 2
        start_y = (canvas_height - board_height) // 2

        return rows, max_cols, start_x, start_y

    def draw_board(self, layout, selected=None):
        self.canvas.delete("all")

        rows, max_cols, start_x, start_y = self._get_geometry(layout)

        for r in range(rows):
            row_length = len(layout[r])
            offset = (max_cols - row_length) / 2

            for c in range(row_length):
                value = layout[r][c]
                if value == 0:
                    continue

                x1 = start_x + (c + offset) * self.cell_size
                y1 = start_y + r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                outline_color = "red" if selected == (r, c) else "black"
                outline_width = 2 if selected == (r, c) else 1

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    outline=outline_color,
                    width=outline_width
                )

                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2

                if value == 1:
                    self.canvas.create_oval(
                        cx - self.peg_radius, cy - self.peg_radius,
                        cx + self.peg_radius, cy + self.peg_radius,
                        fill="black"
                    )
                elif value == 2:
                    self.canvas.create_oval(
                        cx - self.peg_radius, cy - self.peg_radius,
                        cx + self.peg_radius, cy + self.peg_radius,
                        outline="black"
                    )

    def get_cell_from_click(self, layout, x, y):
        rows, max_cols, start_x, start_y = self._get_geometry(layout)

        for r in range(rows):
            row_length = len(layout[r])
            offset = (max_cols - row_length) / 2

            for c in range(row_length):
                if layout[r][c] == 0:
                    continue

                x1 = start_x + (c + offset) * self.cell_size
                y1 = start_y + r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                if x1 <= x <= x2 and y1 <= y <= y2:
                    return (r, c)

        return None