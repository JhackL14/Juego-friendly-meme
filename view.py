

import tkinter as tk
from tkinter import messagebox

class BombaView:

    def __init__(self, controller):
        self.controller = controller

        self.root = tk.Tk()
        self.root.title("Desactivación de Bomba")
        self.root.geometry("500x500")
        self.root.config(bg="#4D4D4D")

        self.timer_label = tk.Label(
            self.root, text="Tiempo: 05:00",
            font=("Arial", 20), fg="red", bg="#4D4D4D"
        )
        self.timer_label.pack(pady=20)

        self.info_label = tk.Label(
            self.root, text="",
            font=("Arial", 14), bg="#4D4D4D", fg="white"
        )
        self.info_label.pack()

        self.boton_pista = tk.Button(
            self.root, text="Mostrar pista",
            command=self.controller.mostrar_pista,
            font=("Arial", 12), bg="#888", fg="white"
        )
        self.boton_pista.pack(pady=5)

        self.frame_modulo = tk.Frame(self.root)
        self.frame_modulo.pack(pady=20)

    # Limpia el frame
    def limpiar_modulo(self):
        for w in self.frame_modulo.winfo_children():
            w.destroy()

    # Popups
    def popup(self, titulo, msg):
        messagebox.showinfo(titulo, msg)

    def popup_error(self, titulo, msg):
        messagebox.showerror(titulo, msg)

    def mainloop(self):
        self.root.mainloop()
