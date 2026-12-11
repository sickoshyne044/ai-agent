import tkinter as tk
from tkinter import scrolledtext
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# Colors
BG = "#111318"
PANEL = "#191D25"
ACCENT = "#5865F2"
TEXT = "#FFFFFF"


def add_message(message):
    chat.config(state=tk.NORMAL)
    chat.insert(tk.END, message)
    chat.config(state=tk.DISABLED)
    chat.see(tk.END)


def send_message(event=None):
    prompt = entry.get().strip()

    if not prompt:
        return

    if not API_KEY:
        add_message("AI: API key not found!\n\n")
        return

    add_message("You: " + prompt + "\n\n")

    entry.delete(0, tk.END)
    send_button.config(state=tk.DISABLED, text="...")

    window.update_idletasks()

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-oss-20b",
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            },
            timeout=60
        )

        response.raise_for_status()

        answer = response.json()["choices"][0]["message"]["content"]
        add_message("AI: " + answer + "\n\n")

    except Exception as error:
        add_message("Error: " + str(error) + "\n\n")

    finally:
        send_button.config(state=tk.NORMAL, text="Send")
        entry.focus_set()


# Main window
window = tk.Tk()
window.title("AI Chat")
window.geometry("700x550")
window.minsize(450, 350)
window.configure(bg=BG)

# Layout
window.grid_columnconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=1)
window.grid_rowconfigure(2, weight=0)

# Header
header = tk.Frame(window, bg=PANEL, height=65)
header.grid(row=0, column=0, sticky="ew")
header.grid_propagate(False)

title = tk.Label(
    header,
    text="AI Chat",
    font=("Arial", 20, "bold"),
    fg=TEXT,
    bg=PANEL
)
title.pack(side=tk.LEFT, padx=25, pady=15)

status = tk.Label(
    header,
    text="● Online",
    font=("Arial", 10),
    fg="#50C878",
    bg=PANEL
)
status.pack(side=tk.RIGHT, padx=25)

# Chat area
chat_frame = tk.Frame(window, bg=BG)
chat_frame.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=15,
    pady=10
)

chat_frame.grid_columnconfigure(0, weight=1)
chat_frame.grid_rowconfigure(0, weight=1)

chat = scrolledtext.ScrolledText(
    chat_frame,
    wrap=tk.WORD,
    font=("Arial", 11),
    bg=BG,
    fg=TEXT,
    insertbackground=TEXT,
    relief=tk.FLAT,
    padx=15,
    pady=15,
    spacing3=8
)

chat.grid(row=0, column=0, sticky="nsew")
chat.config(state=tk.DISABLED)

add_message("AI: Hello! How can I help you today?\n\n")

# Bottom input panel
bottom = tk.Frame(
    window,
    bg=PANEL,
    padx=15,
    pady=12
)

bottom.grid(
    row=2,
    column=0,
    sticky="ew",
    padx=15,
    pady=(0, 15)
)

bottom.grid_columnconfigure(0, weight=1)

entry = tk.Entry(
    bottom,
    font=("Arial", 12),
    bg="#252A35",
    fg=TEXT,
    insertbackground=TEXT,
    relief=tk.FLAT,
    bd=0
)

entry.grid(
    row=0,
    column=0,
    sticky="ew",
    ipady=10,
    padx=(0, 10)
)

entry.bind("<Return>", send_message)

send_button = tk.Button(
    bottom,
    text="Send",
    command=send_message,
    font=("Arial", 10, "bold"),
    bg=ACCENT,
    fg=TEXT,
    activebackground="#4752C4",
    activeforeground=TEXT,
    relief=tk.FLAT,
    cursor="hand2",
    padx=20,
    pady=8
)

send_button.grid(row=0, column=1)

entry.focus_set()

window.mainloop()
