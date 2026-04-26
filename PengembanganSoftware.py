import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class SistemPakarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Software")
        self.root.geometry("800x500")

        root.columnconfigure(0, weight=1)
        root.columnconfigure(1, weight=2)

        frame = ttk.Frame(root, padding=15)
        frame.grid(row=0, column=0, sticky="nsew")

        self.p = tk.StringVar()
        self.s = tk.StringVar()
        self.d = tk.StringVar()

        self.create_combo(frame, "Butuh Perubahan?", self.p, ["ya","tidak"], 0)
        self.create_combo(frame, "Skala?", self.s, ["kecil","sedang","besar"], 1)
        self.create_combo(frame, "Ada Deadline?", self.d, ["ya","tidak"], 2)

        self.hasil = ttk.Label(frame, text="", font=("Arial", 11))
        self.hasil.grid(row=3, column=0, pady=10)

        frame_graph = ttk.Frame(root)
        frame_graph.grid(row=0, column=1, sticky="nsew")

        self.fig = Figure(figsize=(4,4))
        self.ax = self.fig.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.fig, master=frame_graph)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        self.p.trace_add("write", self.update)
        self.s.trace_add("write", self.update)
        self.d.trace_add("write", self.update)

    def create_combo(self, parent, label, var, values, row):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w")
        combo = ttk.Combobox(parent, textvariable=var, values=values, state="readonly")
        combo.grid(row=row, column=1, sticky="ew")

    def update(self, *args):
        p, s, d = self.p.get(), self.s.get(), self.d.get()

        if not p or not s or not d:
            return

        if p == "ya" and d == "ya":
            metode = "Agile Scrum"
        elif p == "ya":
            metode = "Agile"
        elif p == "tidak" and s == "besar":
            metode = "Waterfall"
        elif d == "ya":
            metode = "Scrum"
        else:
            metode = "Waterfall"

        self.hasil.config(text=f"Metode: {metode}")
        self.update_grafik(p, s, d)

    def update_grafik(self, p, s, d):
        self.ax.clear()

        nilai = [
            1 if p == "ya" else 0,
            {"kecil":1, "sedang":2, "besar":3}[s],
            1 if d == "ya" else 0
        ]

        self.ax.bar(["Perubahan","Skala","Deadline"], nilai)
        self.canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemPakarApp(root)
    root.mainloop()