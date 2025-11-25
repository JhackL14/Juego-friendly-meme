

import tkinter as tk
import threading
import time
import random
from model import BombaModel
from view import BombaView

class BombaController:

    def __init__(self):
        self.model = BombaModel()
        self.view = BombaView(self)

        self.iniciar_modulo1()
        threading.Thread(target=self.temporizador, daemon=True).start()

    # TIMER
    def temporizador(self):
        while self.model.tiempo_restante > 0 and not self.model.juego_terminado:
            mins = self.model.tiempo_restante // 60
            secs = self.model.tiempo_restante % 60
            self.view.timer_label.config(text=f"Tiempo: {mins:02d}:{secs:02d}")
            time.sleep(1)
            self.model.tiempo_restante -= 1

        if not self.model.juego_terminado:
            self.explosion()

    # PISTA
    def mostrar_pista(self):
        win = tk.Toplevel(self.view.root)
        win.title("Pista")
        win.geometry("400x600")
        win.config(bg="#4D4D4D")

        tk.Label(win, text="PISTA", font=("Arial", 16, "bold"),
                 bg="#4D4D4D", fg="#00FF00").pack(pady=10)

        tk.Label(win, text=self.model.pista_actual, wraplength=350,
                 font=("Arial", 13), bg="#4D4D4D", fg="white").pack(pady=10)

        tk.Button(win, text="Cerrar", command=win.destroy,
                  bg="#4D4D4D", fg="white").pack()

    #MÓDULO 1
    def iniciar_modulo1(self):
        self.view.limpiar_modulo()
        self.view.info_label.config(text="Módulo 1: Cortar el cable correcto")

        cables = self.model.generar_cables()
        self.model.pista_actual = self.model.pista_modulo1()

        canvas = tk.Canvas(self.view.frame_modulo, width=380, height=260, bg="#222")
        canvas.pack()

        y_positions = [40, 80, 120, 160, 200]

        for idx, color in enumerate(cables):
            y = y_positions[idx]
            line_id = canvas.create_line(
                20, y, 360, y, fill=color, width=14, capstyle=tk.ROUND
            )
            canvas.tag_bind(line_id, "<Button-1>",
                            lambda e, pos=idx: self.validar_cable(pos))

    def validar_cable(self, idx):
        if idx == self.model.cable_correcto:
            self.view.popup("Correcto", "Cortaste el cable correcto.")
            self.iniciar_modulo2()
        else:
            self.explosion()

    #MÓDULO 2
    def iniciar_modulo2(self):
        self.view.limpiar_modulo()

        self.view.info_label.config(text="Módulo 2: Código Extendido")

        codigo = self.model.generar_codigo()
        self.model.pista_actual = self.model.pista_modulo2()

        tk.Label(
            self.view.frame_modulo,
            text=f"Código inicial: {codigo}",
            font=("Arial", 18), fg="white", bg="#4D4D4D"
        ).pack(pady=15)

        entry = tk.Entry(self.view.frame_modulo, font=("Arial", 22),
                         width=6, bg="#4D4D4D", fg="white", justify="center")
        entry.pack(pady=10)

        tk.Button(
            self.view.frame_modulo, text="Enviar",
            font=("Arial", 14), bg="#4D4D4D", fg="white",
            command=lambda: self.validar_codigo(entry.get())
        ).pack()

    def validar_codigo(self, s):
        if s == self.model.codigo_correcto:
            self.view.popup("Correcto", "Código aceptado.")
            self.iniciar_modulo3()
        else:
            self.view.popup_error("Incorrecto", "Ese no es el código correcto.")
            self.explosion()

    #MÓDULO 3 
    def iniciar_modulo3(self):
        self.view.limpiar_modulo()

        self.model.iniciar_modulo3()
        self.model.pista_actual = "Estoy cansado son las 2:24 AM."

        self.view.info_label.config(text="""Módulo: Reacción Extrema
        Presiona la barra espaciadora cuando el cuadro se ponga VERDE.""")

        self.label = tk.Label(
            self.view.frame_modulo,
            text="Prepárate...",
            font=("Arial", 22),
            fg="white", bg="#2b2b2b"
        )
        self.label.pack(pady=20)

        self.box = tk.Label(self.view.frame_modulo,
                            width=20, height=8, bg="gray")
        self.box.pack(pady=30)

        self.view.root.bind("<space>", self.reaccionar)

        self.iniciar_ronda()

    def iniciar_ronda(self):
        self.model.puede_reaccionar = False
        self.model.current_color = "gray"

        self.label.config(text=f"Ronda {self.model.aciertos+1}/3")

        def hilo():
            cambios = random.randint(5, 8)
            opciones = ["grey", "blue", "grey", "blue", "red"]

            for _ in range(cambios):
                if not self.model.jugando:
                    return
                color = random.choice(opciones)
                self.model.current_color = color
                self.view.root.after(0, lambda c=color: self.box.config(bg=c))
                time.sleep(0.2)

            # Verde final
            self.model.current_color = "green"
            self.view.root.after(0, lambda: self.box.config(bg="green"))
            self.model.puede_reaccionar = True

            def limite():
                time.sleep(0.3)
                if self.model.puede_reaccionar:
                    self.fallo("Muy lento")

            threading.Thread(target=limite, daemon=True).start()

        threading.Thread(target=hilo, daemon=True).start()

    def reaccionar(self, event):
        color = self.model.current_color

        if color == "red":
            self.explosion()
            return

        if self.model.puede_reaccionar and color == "green":
            self.acierto()
            return

        self.fallo("Presionaste antes del verde")

    def acierto(self):
        self.model.puede_reaccionar = False
        self.box.config(bg="gray")

        self.model.aciertos += 1
        self.label.config(text="¡Acierto!")

        if self.model.aciertos == 3:
            self.victoria()
            return

        self.view.root.after(1000, self.iniciar_ronda)

    def fallo(self, msg):
        self.model.jugando = False
        self.model.current_color = "red"
        self.box.config(bg="red")

        self.label.config(text=f"Fallo: {msg}. Reiniciando...")

        def reiniciar():
            time.sleep(1.2)
            self.model.iniciar_modulo3()
            self.view.root.after(0, self.iniciar_ronda)

        threading.Thread(target=reiniciar, daemon=True).start()

 
    def explosion(self):
        self.model.juego_terminado = True
        self.view.popup_error("BOOM", "La bomba explotó")
        self.view.root.destroy()

    def victoria(self):
        self.model.juego_terminado = True
        self.view.popup("Éxito", "Bomba desactivada")
        self.view.root.destroy()
