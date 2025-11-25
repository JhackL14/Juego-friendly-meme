

import random
import time
from collections import Counter

TIEMPO_TOTAL = 300

class BombaModel:

    def __init__(self):
        self.tiempo_restante = TIEMPO_TOTAL
        self.juego_terminado = False
        self.pista_actual = ""

        # Módulo 1
        self.colores_cables = []
        self.cable_correcto = None

        # Módulo 2
        self.codigo_inicial = ""
        self.codigo_correcto = ""

        # Módulo 3
        self.aciertos = 0
        self.jugando = False
        self.puede_reaccionar = False
        self.current_color = "gray"

    
    #           MODULO 1
   
    def generar_cables(self):
        self.colores_cables = random.sample(
            ["red", "blue", "yellow", "green", "white", "black",
             "orange", "purple", "cyan", "pink"], 5
        )
        self.cable_correcto = self.resolver_reglas()
        return self.colores_cables

    def resolver_reglas(self):
        cables = self.colores_cables

        if "red" in cables:
            return 2
        if cables[3] == "purple":
            return 2
        if cables.count("blue") == 2:
            for i, c in enumerate(cables):
                if c != "blue":
                    return i
        if cables[4] == "black":
            return 3
        return 1

    def pista_modulo1(self):
        return (
            "Hay 5 cables. Para identificar el correcto sigue estas reglas (solo una se cumple):\n\n"
            "1. Si hay un cable ROJO → corta el 3° cable.\n"
            "2. Si el 4° cable es MORADO → corta el 3° desde abajo.\n"
            "3. Si hay EXACTAMENTE 2 cables AZULES → corta el primer cable que NO sea azul.\n"
            "4. Si el último cable es NEGRO → corta el de arriba de ese.\n"
            "5. Si nada de lo anterior aplica → corta el 2° cable."
        )

  
    #           MODULO 2
    
    def generar_codigo(self):
        self.codigo_inicial = "".join(str(random.randint(0, 9)) for _ in range(4))
        self.codigo_correcto = self.resolver_codigo(self.codigo_inicial)
        print(self.codigo_correcto)
        return self.codigo_inicial

    def resolver_codigo(self, base):
        nums = [int(x) for x in base]

        if any(n % 2 == 0 for n in nums):
            nums[0], nums[-1] = nums[-1], nums[0]

        if sum(nums) > 15:
            nums = [(n + 1) % 10 if n % 2 == 1 else n for n in nums]

        consecutivo = any(10 * nums[i] + nums[i + 1] > 50 for i in range(3))
        if consecutivo:
            nums = nums[::-1]

        counts = Counter(nums)
        if 2 in counts.values() and list(counts.values()).count(2) == 1:
            nums = [(n - 2) % 10 if n % 2 == 0 else n for n in nums]

        if nums[-1] == 0:
            nums[1] = max(nums) - min(nums)

        if nums[0] > 5 and nums[-1] > 5:
            nums[2] = (nums[0] + nums[-1]) % 10

        return "".join(str(n) for n in nums)

    def pista_modulo2(self):
        return (
            "El código inicial está compuesto por cuatro cifras.\n"
            "TRANSFORMACIONES (en orden):\n\n"
            "1. Si hay algún dígito par, intercambia el primero y el último.\n"
            "2. Si la suma es > 15, suma +1 a cada impar.\n"
            "3. Si dos dígitos consecutivos forman >50, invierte.\n"
            "4. Si un dígito se repite dos veces, resta 2 a los pares.\n"
            "5. Si termina en 0 → segundo = max - min.\n"
            "6. Si primero y último >5 → tercer = suma."
        )

    
    #           MODULO 3
    
    def iniciar_modulo3(self):
        self.aciertos = 0
        self.jugando = True
        self.puede_reaccionar = False
        self.current_color = "gray"
