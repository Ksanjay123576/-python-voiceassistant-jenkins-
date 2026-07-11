import tkinter as tk


class ChatUI:

    def __init__(self, parent, jenkins_logo=None, user_logo=None):

        self.jenkins_logo = jenkins_logo
        self.user_logo = user_logo

        self.canvas = tk.Canvas(
            parent,
            bg="#202123",
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            parent,
            orient="vertical",
            command=self.canvas.yview
        )

        self.chat_frame = tk.Frame(
            self.canvas,
            bg="#202123"
        )

        self.chat_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window(
            (0, 0),
            window=self.chat_frame,
            anchor="nw",
            width=480
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

    def add_message(self, sender, message):

        row = tk.Frame(
            self.chat_frame,
            bg="#202123"
        )

        row.pack(
            fill="x",
            pady=8,
            padx=10
        )

        if sender == "Jenkins":

            avatar = tk.Label(
                row,
                image=self.jenkins_logo,
                bg="#202123"
            )

            avatar.pack(
                side="left",
                padx=8
            )

            bubble = tk.Label(
                row,
                text=message,
                bg="#2d2d2d",
                fg="white",
                wraplength=250,
                justify="left",
                padx=12,
                pady=10,
                font=("Arial",11)
            )

            bubble.pack(
                side="left"
            )

        else:

            bubble = tk.Label(
                row,
                text=message,
                bg="#2563eb",
                fg="white",
                wraplength=330,
                justify="left",
                padx=15,
                pady=10,
                font=("Arial",11)
            )

            bubble.pack(
                side="right",
                padx=8
            )

            avatar = tk.Label(
                row,
                image=self.user_logo,
                bg="#202123"
            )

            avatar.pack(
                side="right"
            )

        self.canvas.update_idletasks()

        self.canvas.yview_moveto(1)