import tkinter as tk
import random

choices = ["Камінь", "Ножиці", "Папір"]

player_score = 0
computer_score = 0

def play(user_choice):
    global player_score, computer_score

    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "Нічия!"
    elif (user_choice == "Камінь" and computer_choice == "Ножиці") or \
         (user_choice == "Ножиці" and computer_choice == "Папір") or \
         (user_choice == "Папір" and computer_choice == "Камінь"):
        result = "Ти виграв!"
        player_score += 1
    else:
        result = "Ти програв!"
        computer_score += 1

    label_result.config(
        text=f"Ти: {user_choice}\nКомп'ютер: {computer_choice}\n{result}"
    )

    label_score.config(
        text=f"Рахунок\nТи: {player_score} | Комп'ютер: {computer_score}"
    )

def new_game():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    label_result.config(text="")
    label_score.config(text="Рахунок\nТи: 0 | Комп'ютер: 0")

window = tk.Tk()
window.title("Камінь Ножиці Папір")
window.geometry("300x350")

label_title = tk.Label(window, text="Обери:", font=("Arial", 14))
label_title.pack(pady=10)

btn_rock = tk.Button(window, text="Камінь", width=15, command=lambda: play("Камінь"))
btn_rock.pack(pady=5)

btn_scissors = tk.Button(window, text="Ножиці", width=15, command=lambda: play("Ножиці"))
btn_scissors.pack(pady=5)

btn_paper = tk.Button(window, text="Папір", width=15, command=lambda: play("Папір"))
btn_paper.pack(pady=5)

label_result = tk.Label(window, text="", font=("Arial", 12))
label_result.pack(pady=10)

label_score = tk.Label(window, text="Рахунок\nТи: 0 | Комп'ютер: 0", font=("Arial", 12))
label_score.pack(pady=10)

btn_new = tk.Button(window, text="Нова гра", width=15, command=new_game)
btn_new.pack(pady=10)

window.mainloop()