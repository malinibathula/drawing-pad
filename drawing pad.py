from tkinter import *
from tkinter import filedialog
from PIL import ImageGrab

# ==========================
# Main Window
# ==========================
root = Tk()
root.title("Drawing Pad")
root.geometry("1000x700")
root.configure(bg="black")

# ==========================
# Variables
# ==========================
pen_color = "black"
pen_size = 3
last_x = None
last_y = None

# ==========================
# Heading
# ==========================
title = Label(
    root,
    text="🎨 Drawing Pad",
    bg="black",
    fg="cyan",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# ==========================
# Canvas
# ==========================
canvas = Canvas(
    root,
    bg="white",
    width=900,
    height=500,
    cursor="cross"
)
canvas.pack()

# ==========================
# Drawing Functions
# ==========================
def start_draw(event):
    global last_x, last_y
    last_x = event.x
    last_y = event.y


def draw(event):
    global last_x, last_y

    if last_x is not None and last_y is not None:
        canvas.create_line(
            last_x,
            last_y,
            event.x,
            event.y,
            fill=pen_color,
            width=pen_size,
            capstyle=ROUND,
            smooth=True
        )

    last_x = event.x
    last_y = event.y


def stop_draw(event):
    global last_x, last_y
    last_x = None
    last_y = None


# ==========================
# Tool Functions
# ==========================
def change_color(color):
    global pen_color
    pen_color = color


def eraser():
    global pen_color
    pen_color = "white"


def increase_brush():
    global pen_size
    pen_size += 1


def decrease_brush():
    global pen_size
    if pen_size > 1:
        pen_size -= 1


def clear_canvas():
    canvas.delete("all")


def save_drawing():

    x = root.winfo_rootx() + canvas.winfo_x()
    y = root.winfo_rooty() + canvas.winfo_y()

    x1 = x + canvas.winfo_width()
    y1 = y + canvas.winfo_height()

    filename = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if filename:
        ImageGrab.grab().crop((x, y, x1, y1)).save(filename)


def exit_app():
    root.destroy()


# ==========================
# Mouse Events
# ==========================
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_draw)

# ==========================
# Buttons Frame
# ==========================
frame = Frame(root, bg="black")
frame.pack(pady=15)

Button(frame, text="⚫ Black", bg="black", fg="white",
       font=("Arial", 11, "bold"),
       command=lambda: change_color("black")).grid(row=0, column=0, padx=5)

Button(frame, text="🔴 Red", bg="red", fg="white",
       font=("Arial", 11, "bold"),
       command=lambda: change_color("red")).grid(row=0, column=1, padx=5)

Button(frame, text="🔵 Blue", bg="blue", fg="white",
       font=("Arial", 11, "bold"),
       command=lambda: change_color("blue")).grid(row=0, column=2, padx=5)

Button(frame, text="🟢 Green", bg="green", fg="white",
       font=("Arial", 11, "bold"),
       command=lambda: change_color("green")).grid(row=0, column=3, padx=5)

Button(frame, text="🧽 Eraser", bg="gray", fg="white",
       font=("Arial", 11, "bold"),
       command=eraser).grid(row=0, column=4, padx=5)

Button(frame, text="➕ Brush", bg="lightgreen",
       font=("Arial", 11, "bold"),
       command=increase_brush).grid(row=0, column=5, padx=5)

Button(frame, text="➖ Brush", bg="lightblue",
       font=("Arial", 11, "bold"),
       command=decrease_brush).grid(row=0, column=6, padx=5)

Button(frame, text="🧹 Clear", bg="orange",
       font=("Arial", 11, "bold"),
       command=clear_canvas).grid(row=0, column=7, padx=5)

Button(frame, text="💾 Save", bg="gold",
       font=("Arial", 11, "bold"),
       command=save_drawing).grid(row=0, column=8, padx=5)

Button(frame, text="❌ Exit", bg="red", fg="white",
       font=("Arial", 11, "bold"),
       command=exit_app).grid(row=0, column=9, padx=5)

# ==========================
# Run Application
# ==========================
root.mainloop()