import tkinter as tk
import random
import string

# -----------------------------
#   WÖRTERLISTE (kannst du erweitern)
# -----------------------------
WOERTER = [
    "python", "computer", "entwicklung", "spiel", "fenster",
    "taste", "schule", "kabel", "internet", "musik",
    "programm", "kamera", "kabel", "monitor", "grafik",
]

# -----------------------------
#   SPIEL-LOGIK
# -----------------------------
class HangmanGame:
    def __init__(self):
        self.reset()

    def reset(self):
        self.wort = random.choice(WOERTER)
        self.erraten = ["_"] * len(self.wort)
        self.versuche_max = 8
        self.versuche = self.versuche_max
        self.benutzte = set()

    def rate(self, buchstabe: str):
        buchstabe = buchstabe.lower()
        if buchstabe in self.benutzte or not buchstabe.isalpha() or len(buchstabe) != 1:
            return "ignoriert"  # kein Abzug, keine Änderung
        self.benutzte.add(buchstabe)

        if buchstabe in self.wort:
            for i, ch in enumerate(self.wort):
                if ch == buchstabe:
                    self.erraten[i] = buchstabe
            return "richtig"
        else:
            self.versuche -= 1
            return "falsch"

    @property
    def gewonnen(self):
        return "_" not in self.erraten

    @property
    def verloren(self):
        return self.versuche <= 0

# -----------------------------
#   GUI
# -----------------------------
class HangmanGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman (Galgenmännchen)")

        self.game = HangmanGame()

        # ----- Layout: Frames
        top = tk.Frame(root)
        top.pack(padx=12, pady=10, fill="x")

        mid = tk.Frame(root)
        mid.pack(padx=12, pady=6)

        bottom = tk.Frame(root)
        bottom.pack(padx=12, pady=10)

        # ----- Canvas für Galgen
        self.canvas = tk.Canvas(top, width=280, height=220, bg="#f4f4f4", highlightthickness=0)
        self.canvas.pack(side="left")

        # Wort + Info rechts vom Canvas
        right = tk.Frame(top)
        right.pack(side="left", padx=12)

        self.label_wort = tk.Label(right, text="", font=("Arial", 28, "bold"))
        self.label_wort.pack(anchor="w", pady=(0, 8))

        self.label_info = tk.Label(right, text="", font=("Segoe UI", 11))
        self.label_info.pack(anchor="w")

        self.label_benutzte = tk.Label(right, text="", font=("Consolas", 10), fg="#444")
        self.label_benutzte.pack(anchor="w", pady=(8, 0))

        # ----- Alphabet-Buttons
        self.buttons = []
        letters = list(string.ascii_uppercase)  # A–Z
        for i, ch in enumerate(letters):
            btn = tk.Button(mid, text=ch, width=3, command=lambda c=ch: self.klick(c))
            btn.grid(row=i // 9, column=i % 9, padx=3, pady=3)
            self.buttons.append(btn)

        # ----- Neustart
        self.btn_restart = tk.Button(bottom, text="Neues Spiel", command=self.neues_spiel)
        self.btn_restart.pack()

        self.refresh_all()

    # -------- Event: Buchstabe geklickt
    def klick(self, ch):
        if self.game.verloren or self.game.gewonnen:
            return
        result = self.game.rate(ch)
        # Button deaktivieren
        for b in self.buttons:
            if b["text"] == ch:
                b.config(state="disabled")
                break
        self.refresh_all()

    # -------- Neues Spiel
    def neues_spiel(self):
        self.game.reset()
        for b in self.buttons:
            b.config(state="normal")
        self.refresh_all()

    # -------- Oberfläche aktualisieren
    def refresh_all(self):
        self.label_wort.config(text=" ".join(self.game.erraten))
        self.label_info.config(
            text=f"Versuche: {self.game.versuche}/{self.game.versuche_max}"
        )
        used = " ".join(sorted(self.game.benutzte)).upper()
        self.label_benutzte.config(text=f"Benutzte Buchstaben: {used}" if used else "")

        self.draw_gallows()

        if self.game.gewonnen:
            self.label_info.config(text="🎉 Gewonnen! Klicke auf ‚Neues Spiel‘.")
        elif self.game.verloren:
            self.label_info.config(text=f"💀 Verloren! Wort war: {self.game.wort.upper()}")

    # -------- Galgen & Figur zeichnen
    def draw_gallows(self):
        c = self.canvas
        c.delete("all")

        # Galgen
        # Boden
        c.create_line(20, 200, 260, 200, width=4)
        # Pfosten
        c.create_line(60, 200, 60, 30, width=4)
        # Querbalken
        c.create_line(60, 30, 170, 30, width=4)
        # Seil
        c.create_line(170, 30, 170, 55, width=4)

        # Wie viele Fehler wurden gemacht?
        fehler = self.game.versuche_max - self.game.versuche

        # Nach und nach Teile zeichnen
        if fehler >= 1:  # Kopf
            c.create_oval(150, 55, 190, 95, width=3)
        if fehler >= 2:  # Körper
            c.create_line(170, 95, 170, 140, width=3)
        if fehler >= 3:  # linker Arm
            c.create_line(170, 110, 145, 125, width=3)
        if fehler >= 4:  # rechter Arm
            c.create_line(170, 110, 195, 125, width=3)
        if fehler >= 5:  # linkes Bein
            c.create_line(170, 140, 150, 175, width=3)
        if fehler >= 6:  # rechtes Bein
            c.create_line(170, 140, 190, 175, width=3)
        if fehler >= 7:  # linke Hand
            c.create_line(145, 125, 140, 132, width=3)
        if fehler >= 8:  # rechte Hand (Game over)
            c.create_line(195, 125, 200, 132, width=3)

# -----------------------------
#   START
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    gui = HangmanGUI(root)
    root.resizable(False, False)
    root.mainloop()