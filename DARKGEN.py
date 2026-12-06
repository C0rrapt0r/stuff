import secrets
import string
import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont


# ---------- LOGIC ----------

def generate_password(length, upper, lower, digits, symbols):
    characters = ""
    if upper:
        characters = characters + string.ascii_uppercase
    if lower:
        characters = characters + string.ascii_lowercase
    if digits:
        characters = characters + string.digits
    if symbols:
        characters = characters + "!@#$%^&*()-_=+"

    if characters == "":
        return ""

    password = ""
    for i in range(length):
        password = password + secrets.choice(characters)
    return password


def update_length(value):
    length_value.set(int(float(value)))
    length_label.config(text=f"LENGTH: {length_value.get()}")


def on_generate():
    password = generate_password(
        length_value.get(),
        use_upper.get(),
        use_lower.get(),
        use_digits.get(),
        use_symbols.get(),
    )
    result_box.delete(0, tk.END)
    if password == "":
        status_label.config(text="Pick at least one character type")
    else:
        result_box.insert(0, password)
        status_label.config(text="")


def on_copy():
    password = result_box.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        status_label.config(text="Copied to clipboard!")


# ---------- THEME SETTINGS (change these to restyle everything) ----------

BG = "#000000"          # background: black
RED = "#ff2a2a"         # main text color
DARK_RED = "#330000"    # buttons, slider track
BRIGHT_RED = "#ff6666"  # hover highlight

PREFERRED_FONTS = [
    "JetBrains Mono",   # first choice
    "Consolas", "DejaVu Sans Mono", "Liberation Mono",
    "Courier New", "Courier",
]


# ---------- WINDOW ----------

root = tk.Tk()
root.title("PASSWORD GENERATOR")
root.geometry("520x680")
root.resizable(False, False)
root.configure(bg=BG)

# Pick the first font from our list that this computer actually has
installed = tkfont.families()
FONT = "Courier"
for name in PREFERRED_FONTS:
    if name in installed:
        FONT = name
        break
print("Using font:", FONT)

# Describe how each type of widget should look
style = ttk.Style()
style.theme_use("clam")

style.configure(".", background=BG, foreground=RED, font=(FONT, 13))
style.configure("TFrame", background=BG)
style.configure("TLabel", background=BG, foreground=RED)

style.configure("TLabelframe", background=BG, bordercolor=RED,
                lightcolor=BG, darkcolor=BG)
style.configure("TLabelframe.Label", background=BG, foreground=RED,
                font=(FONT, 12, "bold"))

style.configure("TCheckbutton", background=BG, foreground=RED, font=(FONT, 13))
style.map("TCheckbutton",
          background=[("active", BG)],
          foreground=[("active", BRIGHT_RED)],
          indicatorcolor=[("selected", RED), ("!selected", BG)])

style.configure("TButton", background=DARK_RED, foreground=RED,
                bordercolor=RED, lightcolor=DARK_RED, darkcolor=DARK_RED,
                font=(FONT, 13, "bold"), padding=8)
style.map("TButton",
          background=[("active", RED)],
          foreground=[("active", BG)])

style.configure("TEntry", fieldbackground=BG, foreground=RED,
                insertcolor=RED, bordercolor=RED,
                lightcolor=BG, darkcolor=BG)

style.configure("Horizontal.TScale", background=RED, troughcolor=DARK_RED,
                bordercolor=BG, lightcolor=RED, darkcolor=RED)

main = ttk.Frame(root, padding=30)
main.pack(fill="both", expand=True)

title = ttk.Label(main, text="> PASSWORD GENERATOR", font=(FONT, 22, "bold"))
title.pack(pady=(0, 25))

# Length
length_value = tk.IntVar(value=16)
length_label = ttk.Label(main, text="LENGTH: 16")
length_label.pack(anchor="w")

length_slider = ttk.Scale(main, from_=6, to=64, orient="horizontal",
                          command=update_length)
length_slider.set(16)
length_slider.pack(fill="x", pady=(8, 20))

# Options group
use_upper = tk.BooleanVar(value=True)
use_lower = tk.BooleanVar(value=True)
use_digits = tk.BooleanVar(value=True)
use_symbols = tk.BooleanVar(value=False)

options = ttk.LabelFrame(main, text=" INCLUDE ", padding=15)
options.pack(fill="x")

ttk.Checkbutton(options, text="Uppercase (A-Z)", variable=use_upper).pack(anchor="w", pady=2)
ttk.Checkbutton(options, text="Lowercase (a-z)", variable=use_lower).pack(anchor="w", pady=2)
ttk.Checkbutton(options, text="Numbers (0-9)", variable=use_digits).pack(anchor="w", pady=2)
ttk.Checkbutton(options, text="Symbols (!@#$)", variable=use_symbols).pack(anchor="w", pady=2)

# Generate button
generate_button = ttk.Button(main, text="[ GENERATE ]", command=on_generate)
generate_button.pack(fill="x", pady=(25, 20))

# Result
result_box = ttk.Entry(main, font=(FONT, 15), justify="center")
result_box.pack(fill="x", ipady=8)

copy_button = ttk.Button(main, text="[ COPY ]", command=on_copy)
copy_button.pack(fill="x", pady=(12, 0))

# Feedback message
status_label = ttk.Label(main, text="", foreground="#aa0000")
status_label.pack(pady=(15, 0))

root.mainloop()