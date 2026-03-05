import tkinter as tk

# Farben (Dark Theme + Neon)
BG_MAIN = "#1E1E1E"
BG_DISPLAY = "#2C2C2C"
FG_TEXT = "#FFFFFF"
FG_NEON = "#00E1FF"
BTN_BG = "#333333"
BTN_BG_HOVER = "#444444"
BTN_EQ_BG = "#00E1FF"
BTN_EQ_FG = "#000000"


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Neon Calculator")
        self.root.geometry("360x520")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)

        self.expression = ""

        self.build_ui()

    def build_ui(self):
        # Display
        self.display = tk.Label(
            self.root,
            text="0",
            font=("Consolas", 32),
            bg=BG_DISPLAY,
            fg=FG_NEON,
            anchor="e",
            padx=20,
            pady=20,
        )
        self.display.pack(fill="both")

        # Button Grid
        btn_frame = tk.Frame(self.root, bg=BG_MAIN)
        btn_frame.pack(expand=True)

        buttons = [
            ["C", "⌫", "/", "*"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", ".", "" , ""],
        ]

        for row in buttons:
            row_frame = tk.Frame(btn_frame, bg=BG_MAIN)
            row_frame.pack(expand=True, fill="both")
            for char in row:
                if char == "":
                    tk.Label(row_frame, bg=BG_MAIN).pack(side="left", expand=True, fill="both")
                    continue
                self.make_button(row_frame, char)

    def make_button(self, frame, text):
        # Spezialfarbe für "="
        if text == "=":
            bg = BTN_EQ_BG
            fg = BTN_EQ_FG
        else:
            bg = BTN_BG
            fg = FG_TEXT

        btn = tk.Label(
            frame,
            text=text,
            font=("Arial", 20, "bold"),
            bg=bg,
            fg=fg,
            padx=10,
            pady=10,
            bd=2,
            relief="ridge",
        )
        btn.pack(side="left", expand=True, fill="both", padx=5, pady=5)

        # Hover Effekt
        def on_enter(e, b=btn):
            if text != "=":
                b.config(bg=BTN_BG_HOVER)

        def on_leave(e, b=btn):
            if text != "=":
                b.config(bg=BTN_BG)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

        # Klick
        btn.bind("<Button-1>", lambda e, char=text: self.on_click(char))

    def on_click(self, char):
        if char == "C":
            self.expression = ""
        elif char == "⌫":
            self.expression = self.expression[:-1]
        elif char == "=":
            try:
                self.expression = str(eval(self.expression))
            except:
                self.expression = "Error"
        else:
            self.expression += char

        self.update_display()

    def update_display(self):
        text = self.expression if self.expression else "0"
        self.display.config(text=text)


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()