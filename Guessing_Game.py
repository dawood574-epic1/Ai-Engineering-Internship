import random
import tkinter as tk

secret_number = random.randint(1, 100)
attempts = 0


def check_guess():
    global attempts

    guess_text = guess_entry.get()

    if not guess_text.isdigit():
        result_label.config(text="Please enter a whole number.", fg="red")
        return

    guess = int(guess_text)
    attempts += 1

    if guess < 1 or guess > 100:
        result_label.config(text="Enter a number from 1 to 100.", fg="red")
    elif guess < secret_number:
        result_label.config(text="Too low! Try a higher number.", fg="blue")
    elif guess > secret_number:
        result_label.config(text="Too high! Try a lower number.", fg="blue")
    else:
        result_label.config(
            text=f"You got it in {attempts} guesses! 🎉",
            fg="green"
        )
        guess_button.config(state="disabled")

    attempts_label.config(text=f"Guesses: {attempts}")
    guess_entry.delete(0, tk.END)


def start_new_game():
    global secret_number, attempts

    secret_number = random.randint(1, 100)
    attempts = 0

    result_label.config(text="I picked a number. Take a guess!", fg="black")
    attempts_label.config(text="Guesses: 0")
    guess_entry.delete(0, tk.END)
    guess_button.config(state="normal")


window = tk.Tk()
window.title("Number Guessing Game")
window.geometry("700x500")
window.resizable(False, False)

title_label = tk.Label(
    window,
    text="Guess the Number!",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=10)

instructions_label = tk.Label(
    window,
    text="I'm thinking of a number from 1 to 100."
)
instructions_label.pack(pady=5)

guess_entry = tk.Entry(window, font=("Arial", 16), justify="center")
guess_entry.pack(pady=10)
guess_entry.bind("<Return>", lambda event: check_guess())

guess_button = tk.Button(
    window,
    text="Check Guess",
    font=("Arial", 12),
    command=check_guess
)
guess_button.pack(pady=5)

result_label = tk.Label(
    window,
    text="I picked a number. Take a guess!",
    font=("Arial", 12)
)
result_label.pack(pady=10)

attempts_label = tk.Label(window, text="Guesses: 0")
attempts_label.pack(pady=5)

new_game_button = tk.Button(
    window,
    text="New Game",
    command=start_new_game
)
new_game_button.pack(pady=5)

window.mainloop()