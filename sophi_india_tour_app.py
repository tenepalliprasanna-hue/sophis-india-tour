import tkinter as tk
from tkinter import messagebox

monuments = {
    "Tajmahal": {
        "info": "The Taj Mahal is a wonderful place made of marble. It was built by Shah Jahan in memory of Mumtaz Mahal.",
        "question": "In which city is the Taj Mahal?",
        "answer": "Agra"
    },
    "Konark Sun Temple": {
        "info": "The magnificent Sun Temple at Konark, Odisha was built by King Narasimha Deva around 1250 CE. It is designed in the shape of Surya God's chariot with seven horses and 24 wheels.",
        "question": "How many horses are shown with the chariot?",
        "answer": "7"
    },
    "Sanchi Stupa": {
        "info": "The Sanchi Stupa is one of the oldest Buddhist monuments in India. It was built by Emperor Ashoka.",
        "question": "Who built the Sanchi Stupa?",
        "answer": "Ashoka"
    },
    "Rani ki Vav": {
        "info": "Rani ki Vav is a magnificent stepwell in Gujarat with beautiful sculptures. It was built by Rani Udayamati.",
        "question": "In which state is Rani ki Vav?",
        "answer": "Gujarat"
    },
    "Red Fort": {
        "info": "The Red Fort is a famous monument in Delhi. It was built by the Mughal emperor Shah Jahan.",
        "question": "In which city is the Red Fort?",
        "answer": "Delhi"
    },
    "Qutub Minar": {
        "info": "Qutub Minar is a famous historical tower in Delhi and one of India's best-known monuments.",
        "question": "In which city is Qutub Minar?",
        "answer": "Delhi"
    },
    "Hampi": {
        "info": "Hampi is a historic site in Karnataka. It was once the capital of the Vijayanagara Empire and is famous for its ruins.",
        "question": "In which state is Hampi?",
        "answer": "Karnataka"
    },
    "Ajanta Caves": {
        "info": "The Ajanta Caves are ancient rock-cut Buddhist caves in Maharashtra, famous for paintings and sculptures.",
        "question": "In which state are the Ajanta Caves?",
        "answer": "Maharashtra"
    },
    "Gateway of India": {
        "info": "The Gateway of India is a famous monument in Mumbai beside the Arabian Sea.",
        "question": "In which city is the Gateway of India?",
        "answer": "Mumbai"
    }
}

score = 0
current_monument = None

def choose_monument():
    global current_monument
    current_monument = monument_var.get()
    data = monuments[current_monument]

    info_label.config(text=data["info"])
    question_label.config(text="Quiz: " + data["question"])
    answer_entry.delete(0, tk.END)
    result_label.config(text="")
    answer_entry.focus()

def check_answer():
    global score

    if current_monument is None:
        messagebox.showinfo("Sophi", "Please choose a monument first!")
        return

    user_answer = answer_entry.get().strip()

    if user_answer.lower() == monuments[current_monument]["answer"].lower():
        score += 10
        result_label.config(text="🎉 Correct! +10 points")
    else:
        result_label.config(
            text="❌ Wrong! The answer is " + monuments[current_monument]["answer"]
        )

    score_label.config(text="⭐ Score: " + str(score))

def reset_game():
    global score, current_monument
    score = 0
    current_monument = None
    monument_var.set("Choose a monument")
    info_label.config(text="Choose a monument and Sophi will tell you about it!")
    question_label.config(text="Your quiz question will appear here.")
    answer_entry.delete(0, tk.END)
    result_label.config(text="")
    score_label.config(text="⭐ Score: 0")

# Main window
root = tk.Tk()
root.title("Sophi's India Tour 🏛️")
root.geometry("700x600")
root.minsize(600, 500)

title = tk.Label(
    root,
    text="🏛️ SOPHI'S INDIA TOUR 🏛️",
    font=("Arial", 24, "bold")
)
title.pack(pady=20)

welcome = tk.Label(
    root,
    text="Hi! I am your tour guide Sophi. Choose a monument!",
    font=("Arial", 13)
)
welcome.pack(pady=5)

monument_var = tk.StringVar(value="Choose a monument")

menu = tk.OptionMenu(root, monument_var, *monuments.keys())
menu.config(font=("Arial", 13), width=25)
menu.pack(pady=15)

choose_button = tk.Button(
    root,
    text="Explore 🚶",
    font=("Arial", 13, "bold"),
    command=choose_monument
)
choose_button.pack(pady=5)

info_label = tk.Label(
    root,
    text="Choose a monument and Sophi will tell you about it!",
    font=("Arial", 13),
    wraplength=600,
    justify="center"
)
info_label.pack(pady=25)

question_label = tk.Label(
    root,
    text="Your quiz question will appear here.",
    font=("Arial", 14, "bold"),
    wraplength=600
)
question_label.pack(pady=10)

answer_entry = tk.Entry(root, font=("Arial", 14), width=30)
answer_entry.pack(pady=10)

check_button = tk.Button(
    root,
    text="Check Answer ✅",
    font=("Arial", 13, "bold"),
    command=check_answer
)
check_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 13, "bold"))
result_label.pack(pady=10)

score_label = tk.Label(
    root,
    text="⭐ Score: 0",
    font=("Arial", 16, "bold")
)
score_label.pack(pady=10)

reset_button = tk.Button(
    root,
    text="🔄 New Game",
    font=("Arial", 12),
    command=reset_game
)
reset_button.pack(pady=10)

root.mainloop()
