import tkinter as tk
from tkinter import font as tkfont

BG_MAIN = "#1e1e1e"
BG_DISPLAY = "#2c2c2c"
FG_DISPLAY = "#00e1ff"
BTN_BG = "#333333"
BTN_HOVER = "#444444"
BTN_FG = "#ffffff"
BTN_EQ_BG = "#00e1ff"
BTN_EQ_FG = "#000000"

WINDOW_W, WINDOW_H = 360, 520
DISPLAY_X, DISPLAY_Y = 10, 10
DISPLAY_W, DISPLAY_H = 340, 110
DISPLAY_PAD = 16
FONT_FAMILY = "Consolas"
FONT_MAX = 34
FONT_MIN = 16


class NeonCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Neon Calculator")
        self.root.geometry(f"{WINDOW_W}x{WINDOW_H}")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)

        self.expression = ""

        self.build_ui()
        self.bind_keys()
        self.update_display()

    def build_ui(self):
        self.display = tk.Label(
            self.root,
            text="0",
            font=(FONT_FAMILY, FONT_MAX, "bold"),
            bg=BG_DISPLAY,
            fg=FG_DISPLAY,
            anchor="e",
            padx=DISPLAY_PAD,
            pady=18,
        )
        self.display.place(x=DISPLAY_X, y=DISPLAY_Y, width=DISPLAY_W, height=DISPLAY_H)

        grid = tk.Frame(self.root, bg=BG_MAIN)
        grid.place(x=10, y=140, width=WINDOW_W - 20, height=WINDOW_H - 150)

        layout = [
            ("C", "DEL", "/", "*"),
            ("7", "8", "9", "-"),
            ("4", "5", "6", "+"),
            ("1", "2", "3", "="),
            ("0", ".", None, None),
        ]

        for r, row in enumerate(layout):
            for c, label in enumerate(row):
                if label is None:
                    spacer = tk.Label(grid, bg=BG_MAIN)
                    spacer.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
                    continue
                colspan = 2 if (r == 4 and c == 0) else 1
                self.create_button(grid, label, r, c, colspan)

        for i in range(4):
            grid.columnconfigure(i, weight=1, uniform="col")
        for i in range(5):
            grid.rowconfigure(i, weight=1, uniform="row")

    def create_button(self, parent, text, row, col, colspan=1):
        is_eq = text == "="
        btn = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 16, "bold"),
            bg=BTN_EQ_BG if is_eq else BTN_BG,
            fg=BTN_EQ_FG if is_eq else BTN_FG,
            activebackground=BTN_EQ_BG if is_eq else BTN_HOVER,
            activeforeground=BTN_EQ_FG if is_eq else BTN_FG,
            bd=0,
            relief="flat",
            cursor="hand2",
            command=lambda t=text: self.on_click(t),
        )
        btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=5, pady=5)

        if not is_eq:
            def on_enter(_): btn.configure(bg=BTN_HOVER)
            def on_leave(_): btn.configure(bg=BTN_BG)
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

    def on_click(self, char):
        if char == "C":
            self.expression = ""
        elif char == "DEL":
            self.expression = self.expression[:-1]
        elif char == "=":
            self.evaluate()
        else:
            if self.expression == "Error":
                self.expression = ""
            if char == "." and self._current_token_has_decimal():
                pass
            else:
                if not self.expression and char in "+*/":
                    pass
                else:
                    if self.expression and self.expression[-1] in "+-*/" and char in "+-*/":
                        self.expression = self.expression[:-1] + char
                    else:
                        self.expression += char
        self.update_display()

    def evaluate(self):
        try:
            expr = self.expression
            if not expr:
                return
            result = eval(expr, {"__builtins__": None}, {})
            if isinstance(result, float):
                text = f"{result:.12g}"
            else:
                text = str(result)
            self.expression = text
        except Exception:
            self.expression = "Error"

    def _current_token_has_decimal(self):
        token = []
        for ch in reversed(self.expression):
            if ch.isdigit() or ch == ".":
                token.append(ch)
            else:
                break
        token = "".join(reversed(token))
        return "." in token

    def update_display(self):
        text = self.expression if self.expression else "0"
        self._auto_fit_font(text)
        self.display.config(text=text)

    def _auto_fit_font(self, text):
        available = DISPLAY_W - 2 * DISPLAY_PAD
        size = FONT_MAX
        fnt = tkfont.Font(family=FONT_FAMILY, size=size, weight="bold")
        width = fnt.measure(text)
        while width > available and size > FONT_MIN:
            size -= 1
            fnt.configure(size=size)
            width = fnt.measure(text)
        self.display.config(font=(FONT_FAMILY, size, "bold"))

    def bind_keys(self):
        for ch in "0123456789+-*/.":
            self.root.bind(ch, lambda e, c=ch: self.on_click(c))

        numpad = {
            "KP_0": "0", "KP_1": "1", "KP_2": "2", "KP_3": "3",
            "KP_4": "4", "KP_5": "5", "KP_6": "6", "KP_7": "7",
            "KP_8": "8", "KP_9": "9",
            "KP_Add": "+", "KP_Subtract": "-",
            "KP_Multiply": "*", "KP_Divide": "/",
            "KP_Decimal": ".",
        }
        for key, val in numpad.items():
            self.root.bind(f"<{key}>", lambda e, v=val: self.on_click(v))

        self.root.bind("<Return>", lambda e: self.on_click("="))
        self.root.bind("<KP_Enter>", lambda e: self.on_click("="))
        self.root.bind("<BackSpace>", lambda e: self.on_click("DEL"))
        self.root.bind("<Escape>", lambda e: self.on_click("C"))
        self.root.bind(",", lambda e: self.on_click("."))


if __name__ == "__main__":
    root = tk.Tk()
    NeonCalculator(root)
    root.mainloop()