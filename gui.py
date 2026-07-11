import tkinter as tk
from ui.chat_ui import ChatUI
import threading
from ui.themes import *
from ui.image_loader import load_logo, load_profile
import main

print("GUI Started")
print("Main Imported")


# ---------------- FUNCTIONS ---------------- #

def add_message(sender, message):
    chat_ui.add_message(sender, message)

def start_assistant():

    status.config(text="Status : Listening")

    add_message("Jenkins", "Assistant Started")

    assistant_thread = threading.Thread(
        target=main.start_jenkins,
        daemon=True
    )

    assistant_thread.start()


def close_app():
    window.destroy()


# ---------------- GUI ---------------- #

window = tk.Tk()
window.configure(bg=BG_COLOR)

window.title("Jenkins AI Assistant")

window.geometry("850x760")

window.resizable(False, False)
logo = load_logo("assets/images/jenkins_logo.png")
profile = load_profile("assets/images/profile.png")
logo_label = tk.Label(
    window,
    image=logo,
    bg=BG_COLOR
)

logo_label.pack(pady=(20, 5))


# Title

title = tk.Label(
    window,
    text="JENKINS AI ASSISTANT",
    font=TITLE_FONT,
    bg=BG_COLOR,
    fg=TEXT_COLOR
)

title.pack(pady=20)


# Status

status = tk.Label(
    window,
    text="Status : Ready",
    font=STATUS_FONT,
    bg=BG_COLOR,
    fg=STATUS_COLOR
)
status.pack(pady=10)


# Chat Box

# Chat Area

chat_container = tk.Frame(
    window,
    bg=BG_COLOR
)

chat_container.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

chat_ui = ChatUI(
    chat_container,
    logo,
    profile
)

chat_ui.add_message(
    "Jenkins",
    "Welcome Sanjay!"
)

# Register callbacks AFTER widgets are created

main.set_gui_callback(add_message)

main.set_status_callback(
    lambda text: status.config(text=f"Status : {text}")
)


# Start Button

start_btn = tk.Button(
    window,
    text="Start Assistant",
    font=BUTTON_FONT,
    width=20,
    height=2,
    bg=START_BUTTON,
    fg="white",
    activebackground=START_BUTTON_ACTIVE,
    activeforeground="white",
    relief="flat",
    bd=0,
    command=start_assistant
)

start_btn.pack(pady=10)



# Exit Button

exit_btn = tk.Button(
    window,
    text="Exit",
    font=BUTTON_FONT,
    width=20,
    height=2,
    bg=EXIT_BUTTON,
    fg="white",
    activebackground=EXIT_BUTTON_ACTIVE,
    activeforeground="white",
    relief="flat",
    bd=0,
    command=close_app
)

exit_btn.pack(pady=10)


window.mainloop()