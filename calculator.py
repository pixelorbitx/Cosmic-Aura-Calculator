import math
import tkinter as tk
import random

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Cosmic Aura | Calculator")
root.geometry("400x620")
root.resizable(False, False)

history = []

BG = "#100B2D"
TEXT = "#FFFFFF"
PURPLE = "#BB5BE0"
CYAN = "#48F0DD"

# ---------------- GALAXY BACKGROUND ----------------

canvas = tk.Canvas(
    root,
    width=400,
    height=620,
    highlightthickness=0
)
canvas.place(x=0, y=0)

# Purple-blue gradient
top = (16, 11, 45)
bottom = (27, 22, 66)

for y in range(620):
    ratio = y / 620

    r = int(top[0] + (bottom[0] - top[0]) * ratio)
    g = int(top[1] + (bottom[1] - top[1]) * ratio)
    b = int(top[2] + (bottom[2] - top[2]) * ratio)

    color = f"#{r:02x}{g:02x}{b:02x}"

    canvas.create_line(
        0, y, 400, y,
        fill=color
    )
# Cosmic nebula glow

canvas.create_oval(
    35, 5, 365, 170,
    fill="#21164A",
    outline=""
)

canvas.create_oval(
    75, 20, 325, 145,
    fill="#30205C",
    outline=""
)
# Floating stars
stars = []

star_colors = [
    "#FFFFFF",
    "#5E1DC7",
    "#48F0DD",
    "#9CBFFF",
    "#E2159E"
]

for i in range(45):
    x = random.randint(0, 400)
    y = random.randint(0, 620)
    size = random.choice([1, 2, 3])

    star = canvas.create_oval(
        x, y, x + size, y + size,
        fill=random.choice(star_colors),
        outline=""
    )

    speed = random.uniform(0.2, 0.8)

    stars.append((star, speed))

# Star animation
def animate_stars():

    for star, speed in stars:

        canvas.move(star, 0, speed)

        position = canvas.coords(star)

        if position and position[1] > 620:

            x = random.randint(0, 400)

            canvas.coords(
                star,
                x, 0, x + 2, 2
            )

    root.after(40, animate_stars)


animate_stars()

# ---------------- TITLE ----------------

# Shadow effect
# Shadow effect
canvas.create_text(
    201, 65,
    text="Cosmic Aura",
    font=("Segoe Script", 27, "bold"),
    fill="#49346F"
)

# Main cursive title
canvas.create_text(
    200, 62,
    text="Cosmic Aura",
    font=("Segoe Script", 27, "bold"),
    fill="#C9A6FF"
)

# Subtitle
canvas.create_text(
    200, 111,
    text="C A L C U L A T E  •  E X P L O R E  •  A C H I E V E",
    font=("Segoe UI", 8),
    fill="#48F0DD"
)

# ---------------- DISPLAY ----------------

display_frame = tk.Frame(
    root,
    bg="#30245C",
    padx=2,
    pady=2
)

display_frame.pack(
    padx=22,
    pady=(150, 18),
    fill="x"
)

display = tk.Entry(
    display_frame,
    font=("Segoe UI", 31, "bold"),
    justify="right",
    bg="#151333",
    fg="#FFFFFF",
    insertbackground="#48F0DD",
    bd=0,
    relief="flat"
)

display.pack(
    fill="x",
    ipady=19,
    padx=1,
    pady=1
)

# ---------------- CALCULATOR FUNCTIONS ----------------

def evaluate_expression():

    expression = display.get()

    allowed = "0123456789+-*/.() "

    if not expression or not all(
        char in allowed for char in expression
    ):
        raise ValueError("Invalid expression")

    return eval(
        expression,
        {"_builtins_": {}},
        {}
    )


def button_click(value):

    if value == "C":

        display.delete(0, tk.END)

    elif value == "⌫":

        current = display.get()

        display.delete(0, tk.END)
        display.insert(0, current[:-1])

    elif value == "×":

        display.insert(tk.END, "*")

    elif value == "÷":

        display.insert(tk.END, "/")

    elif value == "%":

        try:
            result = evaluate_expression() / 100

            display.delete(0, tk.END)
            display.insert(tk.END, str(result))

        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error")

    elif value == "√":

        try:
            result = math.sqrt(evaluate_expression())

            display.delete(0, tk.END)
            display.insert(tk.END, str(result))

        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error")

    elif value == "=":

        try:
            expression = display.get()
            result = evaluate_expression()

            history.append(
                f"{expression} = {result}"
            )

            display.delete(0, tk.END)
            display.insert(tk.END, str(result))

        except ZeroDivisionError:

            display.delete(0, tk.END)
            display.insert(tk.END, "Cannot divide by zero")

        except:

            display.delete(0, tk.END)
            display.insert(tk.END, "Error")

    else:

        display.insert(tk.END, value)


# ---------------- HISTORY ----------------

def show_history():

    history_window = tk.Toplevel(root)

    history_window.title("Cosmic Aura | History")
    history_window.geometry("350x400")
    history_window.configure(bg="#171239")

    tk.Label(
        history_window,
        text="✦ CALCULATION HISTORY ✦",
        font=("Segoe Script", 15, "bold"),
        bg="#171239",
        fg="#C9A6FF"
    ).pack(pady=18)

    history_text = tk.Text(
        history_window,
        font=("Segoe UI", 12),
        bg="#201A49",
        fg="#48F0DD",
        height=12,
        width=35,
        bd=0,
        relief="flat"
    )

    history_text.pack(
        padx=12,
        pady=10
    )

    if history:

        for item in reversed(history):
            history_text.insert(
                tk.END,
                item + "\n"
            )

    else:

        history_text.insert(
            tk.END,
            "No calculations yet!"
        )

    history_text.config(state="disabled")


# ---------------- BUTTON FRAME ----------------

button_frame = tk.Frame(
    root,
    bg="#171239"
)

button_frame.pack(
    expand=True,
    fill="both",
    padx=12,
    pady=(8, 42)
)

buttons = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["√", "0", ".", "="]
]

# Button colors
number_color = "#30204F"
operator_color = "#59358A"
special_color = "#7040A8"
equal_color = "#C69AFF"
# Hover effects
hover_color = "#58358A"

for r, row in enumerate(buttons):

    for c, value in enumerate(row):

        if value == "=":
            color = equal_color

        elif value in ["+", "-", "×", "÷"]:
            color = operator_color

        elif value in ["C", "⌫", "%", "√"]:
            color = special_color

        else:
            color = number_color

        btn = tk.Button(
            button_frame,
            text=value,
            font=("Segoe UI", 19, "bold"),
            bg=color,
            fg=TEXT,
            activebackground="#48F0DD",
            activeforeground="#100B2D",
            bd=0,
            relief="flat",
            highlightthickness=1,
            highlightbackground="#15EC0D",
            cursor="hand2",
            command=lambda x=value: button_click(x)
        )

        btn.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=5,
            pady=5
        )

        # Individual hover effects
        btn.bind(
            "<Enter>",
            lambda event, b=btn: b.config(
                bg=hover_color
            )
        )

        btn.bind(
            "<Leave>",
            lambda event, b=btn, original=color: b.config(
                bg=original
            )
        )

# Equal button special hover
# Make all buttons equally sized
for i in range(5):
    button_frame.rowconfigure(i, weight=1)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)


# ---------------- KEYBOARD SUPPORT ----------------

def keyboard_input(event):

    key = event.keysym
    char = event.char

    if key in ("Return", "KP_Enter"):
        button_click("=")

    elif key == "BackSpace":
        button_click("⌫")

    elif key == "Escape":
        button_click("C")

    elif char and char.lower() == "r":
        button_click("√")

    elif char in "0123456789+-*/.%":
        button_click(char)

    return "break"


display.bind("<KeyPress>", keyboard_input)
display.focus_set()


# ---------------- HISTORY BUTTON ----------------

history_button = tk.Button(
    root,
    text="✧  HISTORY  ✧",
    font=("Segoe UI", 11, "bold"),
    bg="#292052",
    fg="#48F0DD",
    activebackground="#9870D8",
    activeforeground="white",
    bd=0,
    relief="flat",
    cursor="hand2",
    command=show_history
)

history_button.place(
    x=125,
    y=578,
    width=150,
    height=32
)

history_button.lift()

root.mainloop()