import tkinter as tk

# ---------- Värit ----------
BG, CARD, CARD2 = "#0e0f1f", "#171936", "#1f2147"
TEXT, MUTED = "#eceefc", "#8b8fb8"
ACCENT, ACCENT2 = "#7c5cff", "#22d3ee"
GOOD, BAD = "#34d399", "#fb7185"
FONT = "Segoe UI"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Arvosanalaskuri")
        self.geometry("800x900")
        self.minsize(700, 760)
        self.configure(bg=BG)
        self.courses = []        # [(nimi, arvosana)]
        self.selected = None     # valittu arvosana 0-10
        self.build_header()
        self.build_input()
        self.res = tk.Frame(self, bg=BG)
        self.res.pack(fill="both", expand=True, padx=32, pady=(4, 22))
        self.refresh()

    # ---------- Otsikko ----------
    def build_header(self):
        head = tk.Frame(self, bg=BG)
        head.pack(fill="x", padx=32, pady=(24, 8))
        tk.Label(head, text="🎓  Arvosanalaskuri", bg=BG, fg=TEXT,
                 font=(FONT, 26, "bold")).pack(anchor="w")
        tk.Label(head, text="Anna kurssin nimi, valitse arvosana ja lisää kurssi listaan.",
                 bg=BG, fg=MUTED, font=(FONT, 11)).pack(anchor="w", pady=(2, 8))
        bar = tk.Canvas(head, height=4, bg=BG, highlightthickness=0)
        bar.pack(fill="x")
        bar.bind("<Configure>", lambda e: self.gradient(bar, e.width))

    def gradient(self, cv, w):
        cv.delete("all")
        a = [int(ACCENT[i:i + 2], 16) for i in (1, 3, 5)]
        b = [int(ACCENT2[i:i + 2], 16) for i in (1, 3, 5)]
        for x in range(w):
            t = x / max(w - 1, 1)
            c = "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
            cv.create_line(x, 0, x, 4, fill=c)

    # ---------- Syöttö ----------
    def build_input(self):
        card = tk.Frame(self, bg=CARD, padx=22, pady=18)
        card.pack(fill="x", padx=32, pady=10)

        tk.Label(card, text="KURSSIN NIMI", bg=CARD, fg=ACCENT2,
                 font=(FONT, 9, "bold")).pack(anchor="w")
        wrap = tk.Frame(card, bg=ACCENT, padx=2, pady=2)
        wrap.pack(fill="x", pady=(6, 14))
        self.entry = tk.Entry(wrap, bg=CARD2, fg=TEXT, insertbackground=ACCENT2,
                              relief="flat", font=(FONT, 14), bd=0)
        self.entry.pack(fill="x", ipady=10, padx=1, pady=1)
        self.entry.focus()
        self.entry.bind("<Return>", lambda e: self.add_course())

        tk.Label(card, text="ARVOSANA", bg=CARD, fg=ACCENT2,
                 font=(FONT, 9, "bold")).pack(anchor="w")
        row = tk.Frame(card, bg=CARD)
        row.pack(fill="x", pady=(6, 4))
        self.gbtns = []
        for g in range(11):
            row.columnconfigure(g, weight=1, uniform="g")
            b = tk.Label(row, text=str(g), bg=CARD2, fg=TEXT, font=(FONT, 13, "bold"),
                         pady=10, cursor="hand2")
            b.grid(row=0, column=g, sticky="nsew", padx=2)
            b.bind("<Button-1>", lambda e, v=g: self.select(v))
            b.bind("<Enter>", lambda e, v=g: self.paint_btn(v, hover=True))
            b.bind("<Leave>", lambda e, v=g: self.paint_btn(v))
            self.gbtns.append(b)
        tk.Label(card, text="0 = hylätty, 1–10 = hyväksytty", bg=CARD, fg=MUTED,
                 font=(FONT, 9)).pack(anchor="w")

        act = tk.Frame(card, bg=CARD)
        act.pack(fill="x", pady=(14, 0))
        self.button(act, "＋  Lisää kurssi", ACCENT, self.add_course).pack(side="left")
        self.button(act, "Tyhjennä kaikki", CARD2, self.clear, fg=MUTED).pack(side="left", padx=10)
        self.msg = tk.Label(act, text="", bg=CARD, fg=BAD, font=(FONT, 10, "bold"))
        self.msg.pack(side="left", padx=6)

    def paint_btn(self, v, hover=False):
        b = self.gbtns[v]
        if self.selected == v:
            b.config(bg=BAD if v == 0 else ACCENT, fg="white")
        else:
            b.config(bg="#2a2d5c" if hover else CARD2, fg=TEXT)

    def select(self, v):
        old, self.selected = self.selected, v
        if old is not None:
            self.paint_btn(old)
        self.paint_btn(v)
        self.msg.config(text="")

    def button(self, parent, text, color, cmd, fg="white"):
        b = tk.Label(parent, text=text, bg=color, fg=fg, font=(FONT, 11, "bold"),
                     padx=20, pady=9, cursor="hand2")
        hover = "#9277ff" if color == ACCENT else "#2a2d5c"
        b.bind("<Enter>", lambda e: b.config(bg=hover))
        b.bind("<Leave>", lambda e: b.config(bg=color))
        b.bind("<Button-1>", lambda e: cmd())
        return b

    # ---------- Toiminnot ----------
    def add_course(self):
        if self.selected is None:
            self.msg.config(text="Valitse ensin arvosana 0–10.")
            return
        name = self.entry.get().strip().capitalize() or f"Kurssi {len(self.courses) + 1}"
        self.courses.append((name, self.selected))
        old, self.selected = self.selected, None
        self.paint_btn(old)
        self.entry.delete(0, "end")
        self.entry.focus()
        self.msg.config(text="")
        self.refresh()

    def remove(self, i):
        del self.courses[i]
        self.refresh()

    def clear(self):
        self.courses.clear()
        self.refresh()

    # ---------- Tulokset ----------
    @staticmethod
    def fmt(x):
        return str(int(x)) if x == int(x) else f"{x:.2f}".replace(".", ",")

    def stat(self, parent, title, value, sub, color):
        c = tk.Frame(parent, bg=CARD, padx=16, pady=14)
        tk.Frame(c, bg=color, height=3).pack(fill="x", pady=(0, 10))
        tk.Label(c, text=title, bg=CARD, fg=MUTED, font=(FONT, 9, "bold")).pack(anchor="w")
        tk.Label(c, text=value, bg=CARD, fg=TEXT, font=(FONT, 28, "bold")).pack(anchor="w")
        tk.Label(c, text=sub, bg=CARD, fg=color, font=(FONT, 10)).pack(anchor="w")
        return c

    def refresh(self):
        for w in self.res.winfo_children():
            w.destroy()
        if not self.courses:
            tk.Label(self.res, text="✨  Lisää ensimmäinen kurssi nähdäksesi tulokset",
                     bg=BG, fg=MUTED, font=(FONT, 13)).pack(pady=40)
            return

        grades = [g for _, g in self.courses]
        avg = sum(grades) / len(grades)
        best = max(self.courses, key=lambda c: c[1])
        worst = min(self.courses, key=lambda c: c[1])
        failed = [n for n, g in self.courses if g < 1]
        ok = not failed

        stats = tk.Frame(self.res, bg=BG)
        stats.pack(fill="x")
        for i in range(3):
            stats.columnconfigure(i, weight=1, uniform="s")
        self.stat(stats, "KESKIARVO", self.fmt(round(avg, 2)), f"{len(grades)} kurssia", ACCENT
                  ).grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        self.stat(stats, "PARAS", self.fmt(best[1]), best[0], GOOD
                  ).grid(row=0, column=1, sticky="nsew", padx=6)
        self.stat(stats, "HEIKOIN", self.fmt(worst[1]), worst[0], BAD if worst[1] < 1 else ACCENT2
                  ).grid(row=0, column=2, sticky="nsew", padx=(6, 0))

        color = GOOD if ok else BAD
        banner = tk.Frame(self.res, bg=color, padx=18, pady=12)
        banner.pack(fill="x", pady=12)
        msg = "✔  Kaikki kurssit hyväksytty" if ok else \
              "✘  Kaikkia kursseja ei ole hyväksytty – hylätty: " + ", ".join(failed)
        tk.Label(banner, text=msg, bg=color, fg="#07101a", font=(FONT, 13, "bold"),
                 wraplength=680, justify="left").pack(anchor="w")

        lst = tk.Frame(self.res, bg=CARD, padx=18, pady=14)
        lst.pack(fill="both", expand=True)
        tk.Label(lst, text="KURSSIT", bg=CARD, fg=ACCENT2,
                 font=(FONT, 9, "bold")).pack(anchor="w", pady=(0, 6))
        for i, (name, g) in enumerate(self.courses):
            r = tk.Frame(lst, bg=CARD)
            r.pack(fill="x", pady=3)
            tk.Label(r, text=name, bg=CARD, fg=TEXT, font=(FONT, 11),
                     width=16, anchor="w").pack(side="left")
            cv = tk.Canvas(r, height=14, bg=CARD2, highlightthickness=0)
            cv.pack(side="left", fill="x", expand=True, padx=10)
            cv.bind("<Configure>", lambda e, c=cv, v=g: self.draw_bar(c, v, e.width))
            tk.Label(r, text=str(g), bg=CARD, fg=GOOD if g >= 1 else BAD,
                     font=(FONT, 11, "bold"), width=3, anchor="e").pack(side="left")
            x = tk.Label(r, text="✕", bg=CARD, fg=MUTED, font=(FONT, 11), cursor="hand2", padx=6)
            x.pack(side="left")
            x.bind("<Button-1>", lambda e, k=i: self.remove(k))
            x.bind("<Enter>", lambda e, w=x: w.config(fg=BAD))
            x.bind("<Leave>", lambda e, w=x: w.config(fg=MUTED))

    def draw_bar(self, cv, grade, w):
        cv.delete("all")
        cv.create_rectangle(0, 0, w * grade / 10, 14, fill=GOOD if grade >= 1 else BAD, width=0)


if __name__ == "__main__":
    App().mainloop()