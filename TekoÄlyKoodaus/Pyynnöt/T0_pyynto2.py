import tkinter as tk
from tkinter import ttk, messagebox, font as tkfont

# ---------- Värit ----------
BG = "#F3F5FA"
CARD = "#FFFFFF"
TEXT = "#1F2937"
MUTED = "#6B7280"
BORDER = "#E5E7EB"
PRIMARY = "#4F46E5"
PRIMARY_HOVER = "#4338CA"
GREEN = "#10B981"
RED = "#EF4444"
BLUE = "#3B82F6"

# Rivien taustavärit arvosanan mukaan
ROW_COLORS = {
    "erinomainen": "#D1FAE5",  # 9–10
    "hyva": "#DBEAFE",         # 7–8,99
    "tyydyttava": "#FEF3C7",   # 5–6,99
    "heikko": "#FEE2E2",       # alle 5
}


def valitse_fontti():
    saatavilla = set(tkfont.families())
    for nimi in ("Segoe UI", "SF Pro Display", "Helvetica Neue", "Ubuntu", "Arial"):
        if nimi in saatavilla:
            return nimi
    return "TkDefaultFont"


class HoverButton(tk.Button):
    """Tasainen nappi, jonka väri muuttuu hiiren alla."""

    def __init__(self, master, bg, hover, fg="white", **kw):
        super().__init__(
            master, bg=bg, fg=fg, activebackground=hover, activeforeground=fg,
            relief="flat", bd=0, cursor="hand2", padx=16, pady=8, **kw,
        )
        self._bg, self._hover = bg, hover
        self.bind("<Enter>", lambda e: self.config(bg=self._hover))
        self.bind("<Leave>", lambda e: self.config(bg=self._bg))


class ArvosanaOhjelma:
    def __init__(self, root):
        self.root = root
        self.root.title("Arvosanalaskuri")
        self.root.geometry("560x720")
        self.root.minsize(520, 640)
        self.root.configure(bg=BG)

        self.F = valitse_fontti()
        self.arvosanat = []  # (kurssi, arvosana)

        self.tyylit()
        self.rakenna()
        self.paivita()

    # ---------- Tyylit ----------
    def tyylit(self):
        s = ttk.Style()
        s.theme_use("clam")
        s.configure(
            "Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT,
            rowheight=34, borderwidth=0, font=(self.F, 11),
        )
        s.configure(
            "Treeview.Heading", background=CARD, foreground=MUTED,
            font=(self.F, 10, "bold"), borderwidth=0, relief="flat",
        )
        s.map("Treeview", background=[("selected", PRIMARY)], foreground=[("selected", "white")])
        s.map("Treeview.Heading", background=[("active", CARD)])
        s.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        s.configure("Vertical.TScrollbar", background=BORDER, troughcolor=CARD, borderwidth=0, arrowsize=0)

    # ---------- Rakenne ----------
    def kortti(self, parent, **grid):
        """Valkoinen kortti ohuella reunalla."""
        outer = tk.Frame(parent, bg=BORDER)
        inner = tk.Frame(outer, bg=CARD)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        return outer, inner

    def rakenna(self):
        # Otsikko
        header = tk.Frame(self.root, bg=PRIMARY)
        header.pack(fill="x")
        tk.Label(header, text="📚  Arvosanalaskuri", bg=PRIMARY, fg="white",
                 font=(self.F, 20, "bold")).pack(anchor="w", padx=24, pady=(18, 0))
        tk.Label(header, text="Lisää arvosanat ja katso paras, huonoin ja keskiarvo",
                 bg=PRIMARY, fg="#C7D2FE", font=(self.F, 10)).pack(anchor="w", padx=24, pady=(2, 18))

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=16)

        # --- Tulokset (kolme korttia) ---
        rivi = tk.Frame(body, bg=BG)
        rivi.pack(fill="x")
        for i in range(3):
            rivi.columnconfigure(i, weight=1, uniform="k")
        self.paras_arvo, self.paras_sub = self.tulos_kortti(rivi, 0, "PARAS", GREEN)
        self.huonoin_arvo, self.huonoin_sub = self.tulos_kortti(rivi, 1, "HUONOIN", RED)
        self.keski_arvo, self.keski_sub = self.tulos_kortti(rivi, 2, "KESKIARVO", BLUE)

        # --- Syöttökortti ---
        outer, syotto = self.kortti(body)
        outer.pack(fill="x", pady=(16, 0))
        syotto.configure(padx=16, pady=14)

        tk.Label(syotto, text="Kurssi / aine", bg=CARD, fg=MUTED, font=(self.F, 9, "bold")).grid(row=0, column=0, sticky="w")
        tk.Label(syotto, text="Arvosana (4–10)", bg=CARD, fg=MUTED, font=(self.F, 9, "bold")).grid(row=0, column=1, sticky="w", padx=(10, 0))

        self.kurssi_var = tk.StringVar()
        self.arvosana_var = tk.StringVar()
        self.kurssi_entry = self.kentta(syotto, self.kurssi_var)
        self.kurssi_entry.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        self.arvosana_entry = self.kentta(syotto, self.arvosana_var, width=8)
        self.arvosana_entry.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=(4, 0))
        HoverButton(syotto, PRIMARY, PRIMARY_HOVER, text="＋ Lisää", font=(self.F, 10, "bold"),
                    command=self.lisaa).grid(row=1, column=2, padx=(10, 0), pady=(4, 0))
        syotto.columnconfigure(0, weight=3)
        syotto.columnconfigure(1, weight=1)

        self.kurssi_entry.bind("<Return>", lambda e: self.arvosana_entry.focus())
        self.arvosana_entry.bind("<Return>", lambda e: self.lisaa())

        # --- Lista ---
        outer, listakortti = self.kortti(body)
        outer.pack(fill="both", expand=True, pady=(16, 0))

        self.puu = ttk.Treeview(listakortti, columns=("kurssi", "arvosana"), show="headings", selectmode="browse")
        self.puu.heading("kurssi", text="KURSSI", anchor="w")
        self.puu.heading("arvosana", text="ARVOSANA", anchor="center")
        self.puu.column("kurssi", anchor="w", width=300)
        self.puu.column("arvosana", anchor="center", width=100)
        for tagi, vari in ROW_COLORS.items():
            self.puu.tag_configure(tagi, background=vari)
        scroll = ttk.Scrollbar(listakortti, orient="vertical", command=self.puu.yview)
        self.puu.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.puu.pack(side="left", fill="both", expand=True)
        self.puu.bind("<Delete>", lambda e: self.poista())
        self.puu.bind("<BackSpace>", lambda e: self.poista())

        self.tyhja = tk.Label(listakortti, text="Ei vielä arvosanoja.\nLisää ensimmäinen yllä olevalla lomakkeella.",
                              bg=CARD, fg=MUTED, font=(self.F, 10), justify="center")

        # --- Alanapit ---
        napit = tk.Frame(body, bg=BG)
        napit.pack(fill="x", pady=(12, 0))
        HoverButton(napit, "#FFFFFF", "#F3F4F6", fg=TEXT, text="Poista valittu",
                    font=(self.F, 10), command=self.poista, highlightthickness=1,
                    highlightbackground=BORDER).pack(side="left")
        HoverButton(napit, "#FFFFFF", "#FEE2E2", fg=RED, text="Tyhjennä kaikki",
                    font=(self.F, 10), command=self.tyhjenna, highlightthickness=1,
                    highlightbackground=BORDER).pack(side="left", padx=8)

        self.arvosana_entry.focus()

    def kentta(self, parent, var, width=20):
        return tk.Entry(
            parent, textvariable=var, font=(self.F, 12), relief="flat", bg="#F9FAFB",
            fg=TEXT, insertbackground=TEXT, highlightthickness=1,
            highlightbackground=BORDER, highlightcolor=PRIMARY, width=width,
        )

    def tulos_kortti(self, parent, sarake, otsikko, vari):
        outer, inner = self.kortti(parent)
        outer.grid(row=0, column=sarake, sticky="nsew", padx=(0 if sarake == 0 else 5, 0 if sarake == 2 else 5))
        tk.Frame(inner, bg=vari, height=4).pack(fill="x")
        tk.Label(inner, text=otsikko, bg=CARD, fg=MUTED, font=(self.F, 9, "bold")).pack(pady=(10, 0))
        arvo = tk.Label(inner, text="–", bg=CARD, fg=vari, font=(self.F, 28, "bold"))
        arvo.pack()
        sub = tk.Label(inner, text=" ", bg=CARD, fg=MUTED, font=(self.F, 9), wraplength=130)
        sub.pack(pady=(0, 12))
        return arvo, sub

    # ---------- Toiminnot ----------
    def lisaa(self):
        teksti = self.arvosana_var.get().strip().replace(",", ".")
        try:
            arvosana = float(teksti)
        except ValueError:
            messagebox.showwarning("Virhe", "Syötä arvosana numerona, esim. 8 tai 8,5.")
            self.arvosana_entry.focus()
            return
        if not 4 <= arvosana <= 10:
            messagebox.showwarning("Virhe", "Arvosanan tulee olla välillä 4–10.")
            self.arvosana_entry.focus()
            return

        kurssi = self.kurssi_var.get().strip() or f"Kurssi {len(self.arvosanat) + 1}"
        self.arvosanat.append((kurssi, arvosana))
        self.kurssi_var.set("")
        self.arvosana_var.set("")
        self.kurssi_entry.focus()
        self.paivita()

    def poista(self):
        valinta = self.puu.selection()
        if valinta:
            indeksi = self.puu.index(valinta[0])
            del self.arvosanat[indeksi]
            self.paivita()

    def tyhjenna(self):
        if self.arvosanat and messagebox.askyesno("Vahvista", "Tyhjennetäänkö kaikki arvosanat?"):
            self.arvosanat.clear()
            self.paivita()

    @staticmethod
    def tagi(arvosana):
        if arvosana >= 9:
            return "erinomainen"
        if arvosana >= 7:
            return "hyva"
        if arvosana >= 5:
            return "tyydyttava"
        return "heikko"

    @staticmethod
    def muotoile(luku, desimaalit=None):
        teksti = f"{luku:.{desimaalit}f}" if desimaalit is not None else f"{luku:g}"
        return teksti.replace(".", ",")

    def paivita(self):
        for rivi in self.puu.get_children():
            self.puu.delete(rivi)
        for kurssi, arvosana in self.arvosanat:
            self.puu.insert("", "end", values=(kurssi, self.muotoile(arvosana)), tags=(self.tagi(arvosana),))

        if not self.arvosanat:
            self.tyhja.place(relx=0.5, rely=0.5, anchor="center")
            for arvo, sub in ((self.paras_arvo, self.paras_sub), (self.huonoin_arvo, self.huonoin_sub),
                              (self.keski_arvo, self.keski_sub)):
                arvo.config(text="–")
                sub.config(text=" ")
            return

        self.tyhja.place_forget()
        paras = max(self.arvosanat, key=lambda x: x[1])
        huonoin = min(self.arvosanat, key=lambda x: x[1])
        keskiarvo = sum(a for _, a in self.arvosanat) / len(self.arvosanat)

        self.paras_arvo.config(text=self.muotoile(paras[1]))
        self.paras_sub.config(text=paras[0])
        self.huonoin_arvo.config(text=self.muotoile(huonoin[1]))
        self.huonoin_sub.config(text=huonoin[0])
        self.keski_arvo.config(text=self.muotoile(keskiarvo, 2))
        self.keski_sub.config(text=f"{len(self.arvosanat)} arvosanan perusteella")


if __name__ == "__main__":
    root = tk.Tk()
    ArvosanaOhjelma(root)
    root.mainloop()