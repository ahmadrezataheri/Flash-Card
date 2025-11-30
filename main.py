from tkinter import *
import pandas as pd
import random

# ================= LOAD DATA =================

# Try loading saved progress first
try:
    df = pd.read_csv("Words_to_learn.csv")
except FileNotFoundError:
    df = pd.read_csv("english_persian_1000.csv")

to_learn = df.to_dict(orient="records")
current_card = {}
flip_timer = None


# ================= WINDOW =================

BACKGROUND_COLOR = "#B1DDC6"

window = Tk()
window.title("FLASHY CARD")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
window.geometry("900x700")


# ================= CANVAS =================

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)

card_front_image = PhotoImage(file="card_front.png")
card_back_image = PhotoImage(file="card_back.png")

canvas_image = canvas.create_image(400, 263, image=card_front_image)

title_text = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"))
word_text = canvas.create_text(400, 300, text="", font=("Ariel", 60, "bold"))

canvas.grid(column=0, row=0)


# ================= FUNCTIONS =================

def next_card():
    """Display a new random English word."""
    global current_card, flip_timer

    # Cancel previous timer if exists
    if flip_timer is not None:
        window.after_cancel(flip_timer)

    # Pick random card
    current_card = random.choice(to_learn)

    # Update UI for front side
    canvas.itemconfig(canvas_image, image=card_front_image)
    canvas.itemconfig(title_text, text="English", fill="black")
    canvas.itemconfig(word_text, text=current_card["English"], fill="black")

    # Set timer to flip card
    flip_timer = window.after(3000, flip_card)


def flip_card():
    """Flip card to show Persian meaning and change to back image."""
    canvas.itemconfig(canvas_image, image=card_back_image)
    canvas.itemconfig(title_text, text="Persian", fill="white")
    canvas.itemconfig(word_text, text=current_card["Persian"], fill="white")


def create_image_button(parent, img, command, bg_color):
    """Create an image-only button with no border."""
    btn = Button(
        parent,
        image=img,
        command=command,
        bg=bg_color,
        activebackground=bg_color,
        bd=0,
        highlightthickness=0,
        cursor="hand2"
    )
    return btn


def is_known():
    """Remove known word from list and save remaining words."""
    global to_learn

    # Remove by matching English word
    to_learn = [card for card in to_learn if card["English"] != current_card["English"]]

    # Save progress
    new_df = pd.DataFrame(to_learn)
    new_df.to_csv("Words_to_learn.csv", index=False)

    next_card()


# ================= BUTTON IMAGES =================

img_cross = PhotoImage(file="cross.png").subsample(7, 7)
img_check = PhotoImage(file="check.png").subsample(7, 7)

# ================= BUTTONS =================

cross_button = create_image_button(window, img_cross, next_card, BACKGROUND_COLOR)
cross_button.grid(column=0, row=1, pady=1, padx=150, sticky="w")

check_button = create_image_button(window, img_check, is_known, BACKGROUND_COLOR)
check_button.grid(column=0, row=1, pady=1, padx=150, sticky="e")


# Start with first card
next_card()

# ================= MAIN LOOP =================

window.mainloop()
