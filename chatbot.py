import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

responses = {
    "hello": "Hello! Nice to meet you.",
    "hi": "Hi there!",
    "how are you": "I am doing well. Thank you for asking.",
    "what is your name": "I am DecodeBot.",
    "who created you": "I was created using Python."
}


def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "date":
        return datetime.now().strftime("%d-%m-%Y")

    elif user_input == "time":
        return datetime.now().strftime("%I:%M:%S %p")

    elif user_input == "help":
        return """
Commands:
hello
hi
how are you
what is your name
who created you
date
time
bye
"""

    elif user_input == "bye":
        root.destroy()
        return ""

    return responses.get(
        user_input,
        "Sorry, I do not understand that."
    )


def send_message():
    user_input = entry.get()

    if user_input.strip() == "":
        return

    chat_area.insert(tk.END, f"You: {user_input}\n")

    response = get_response(user_input)

    if response:
        chat_area.insert(tk.END, f"Bot: {response}\n\n")

    entry.delete(0, tk.END)
    chat_area.see(tk.END)


root = tk.Tk()
root.title("DecodeBot")
root.geometry("700x500")
root.configure(bg="black")

title = tk.Label(
    root,
    text="DECODEBOT",
    bg="black",
    fg="white",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

chat_area = scrolledtext.ScrolledText(
    root,
    bg="black",
    fg="white",
    insertbackground="white",
    font=("Consolas", 11)
)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

frame = tk.Frame(root, bg="black")
frame.pack(fill=tk.X, padx=10, pady=10)

entry = tk.Entry(
    frame,
    bg="black",
    fg="white",
    insertbackground="white",
    font=("Arial", 12)
)
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

send_btn = tk.Button(
    frame,
    text="Send",
    bg="white",
    fg="black",
    command=send_message
)
send_btn.pack(side=tk.RIGHT)

root.mainloop()