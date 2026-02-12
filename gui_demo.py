import tkinter as tk

# ---- GUI Window ----
root = tk.Tk()
root.title("Sprint 0 GUI Demo")

# ---- Text ----
title_label = tk.Label(root, text="Solitare: Sprint0 prototype")
title_label.pack(pady=10)

# ---- Lines (Canvas Board Grid) ----
canvas = tk.Canvas(root, width=350, height=350)
canvas.pack(pady=10)

rows = 7
cols = 7
cell_size = 40

for row in range(rows):
    for col in range(cols):
        x1 = col * cell_size + 20
        y1 = row * cell_size + 20
        x2 = x1 + cell_size
        y2 = y1 + cell_size

        # Draw only cross-shaped board like English Solitaire
        if (2 <= row <= 4) or (2 <= col <= 4):
            canvas.create_rectangle(x1, y1, x2, y2)


# ---- Checkbox ----
record_var = tk.BooleanVar()
record_checkbox = tk.Checkbutton(root, text="Record game (checkbox)", variable=record_var)
record_checkbox.pack(pady=5)

# ---- Radio Buttons ----
board_var = tk.StringVar(value="English")
radio_frame = tk.LabelFrame(root, text="Board Type (radio buttons)")
radio_frame.pack(pady=10)

tk.Radiobutton(radio_frame, text="English", variable=board_var, value="English").pack(anchor="w")
tk.Radiobutton(radio_frame, text="Hexagon", variable=board_var, value="Hexagon").pack(anchor="w")
tk.Radiobutton(radio_frame, text="Diamond", variable=board_var, value="Diamond").pack(anchor="w")

root.mainloop()
