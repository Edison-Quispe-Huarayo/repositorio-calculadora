import tkinter as tk
from tkinter import messagebox

class CalculadoraModern:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("350x520")
        self.root.configure(bg="#1e1e2e")  # Fondo oscuro elegante
        self.root.resizable(False, False)

        # Variable para almacenar la expresión matemática
        self.expresion = ""

        # Pantalla de visualización
        self.pantalla_var = tk.StringVar()
        self.crear_pantalla()

        # Contenedor para los botones
        self.crear_botones()

    def crear_pantalla(self):
        # Marco de la pantalla
        marco_pantalla = tk.Frame(self.root, bg="#1e1e2e", bd=0)
        marco_pantalla.pack(expand=True, fill="both", padx=10, pady=20)

        # Entrada de texto (Label configurado para parecer pantalla)
        pantalla = tk.Label(
            marco_pantalla, 
            textvariable=self.pantalla_var, 
            font=("Arial", 32, "bold"), 
            anchor="e", 
            bg="#1e1e2e", 
            fg="#cdd6f4", 
            padx=15
        )
        pantalla.pack(expand=True, fill="both")
        self.pantalla_var.set("0")

    def crear_botones(self):
        # Marco para la cuadrícula de botones
        marco_botones = tk.Frame(self.root, bg="#1e1e2e")
        marco_botones.pack(expand=True, fill="both", padx=10, pady=10)

        # Configuración de botones: (Texto, Fila, Columna, Color de fondo, Color de texto)
        # Usamos una paleta de colores estilo "Catppuccin" o "Dracula"
        botones = [
            ('C', 0, 0, '#f38ba8', '#11111b'), ('(', 0, 1, '#313244', '#cdd6f4'), (')', 0, 2, '#313244', '#cdd6f4'), ('/', 0, 3, '#fab387', '#11111b'),
            ('7', 1, 0, '#45475a', '#cdd6f4'), ('8', 1, 1, '#45475a', '#cdd6f4'), ('9', 1, 2, '#45475a', '#cdd6f4'), ('*', 1, 3, '#fab387', '#11111b'),
            ('4', 2, 0, '#45475a', '#cdd6f4'), ('5', 2, 1, '#45475a', '#cdd6f4'), ('6', 2, 2, '#45475a', '#cdd6f4'), ('-', 2, 3, '#fab387', '#11111b'),
            ('1', 3, 0, '#45475a', '#cdd6f4'), ('2', 3, 1, '#45475a', '#cdd6f4'), ('3', 3, 2, '#45475a', '#cdd6f4'), ('+', 3, 3, '#fab387', '#11111b'),
            ('0', 4, 0, '#45475a', '#cdd6f4'), ('.', 4, 1, '#45475a', '#cdd6f4'), ('⌫', 4, 2, '#313244', '#cdd6f4'), ('=', 4, 3, '#a6e3a1', '#11111b')
        ]
        print("hola mundo")
        # Configurar peso de filas y columnas para que sean responsivas dentro de su contenedor
        for i in range(5):
            marco_botones.rowconfigure(i, weight=1)
        for i in range(4):
            marco_botones.columnconfigure(i, weight=1)

        # Renderizar botones en la interfaz
        for texto, fila, col, bg_color, fg_color in botones:
            btn = tk.Button(
                marco_botones, 
                text=texto, 
                font=("Arial", 16, "bold"),
                bg=bg_color, 
                fg=fg_color, 
                bd=0, 
                relief="flat",
                activebackground="#585b70",
                activeforeground="#cdd6f4",
                command=lambda t=texto: self.al_presionar_boton(t)
            )
            # padx y pady aquí dan el espaciado tipo "grid" entre botones
            btn.grid(row=fila, column=col, sticky="nsew", padx=4, pady=4)

    def al_presionar_boton(self, boton):
        if boton == 'C':
            self.expresion = ""
            self.pantalla_var.set("0")
        
        elif boton == '⌫':
            self.expresion = self.expresion[:-1]
            self.pantalla_var.set(self.expresion if self.expresion else "0")
            
        elif boton == '=':
            try:
                # eval() evalúa la cadena de texto como una operación matemática
                resultado = str(eval(self.expresion))
                # Formatear si es un entero flotante innecesario (ej: 5.0 -> 5)
                if resultado.endswith('.0'):
                    resultado = resultado[:-2]
                self.pantalla_var.set(resultado)
                self.expresion = resultado # Permitir seguir operando con el resultado
            except ZeroDivisionError:
                messagebox.showerror("Error", "No se puede dividir entre 0")
                self.expresion = ""
                self.pantalla_var.set("0")
            except Exception:
                messagebox.showerror("Error", "Operación inválida")
                self.expresion = ""
                self.pantalla_var.set("0")
        else:
            # Si la pantalla tiene un '0' inicial y se presiona un número, lo reemplazamos
            if self.expresion == "" and boton not in ['+', '-', '*', '/', '.', '(', ')']:
                self.expresion = boton
            else:
                self.expresion += boton
            self.pantalla_var.set(self.expresion)

# Inicialización de la app
if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraModern(root)
    root.mainloop()