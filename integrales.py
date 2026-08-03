import tkinter as tk
from tkinter import ttk
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Estilo de Colores
COLOR_PIZARRON = "#1A3C29"
COLOR_TIZA_BLANCA = "#FFFFFF"
COLOR_TIZA_AMARILLA = "#FFD700"
COLOR_TIZA_MENTA = "#76EEC6"

class CalculadoraIntegralesInteractiva:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Integrales Numéricas")
        self.root.geometry("1280x850")
        self.root.configure(bg="#121212")

        self.keyboard_visible = False
        self.animating_keyboard = False
        self.active_entry = None
        self.active_entry_name = "f(x)"

        self.crear_encabezado()

        # Contenedor principal dividido
        main_pane = tk.PanedWindow(self.root, orient=tk.HORIZONTAL, bg="#121212", sashwidth=6)
        main_pane.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

        # Panel Izquierdo: Formulario + Teclado Desplegable
        self.left_frame = tk.Frame(main_pane, bg="#1E1E1E", padx=15, pady=15)
        main_pane.add(self.left_frame, minsize=480)

        self.crear_entradas_datos(self.left_frame)
        self.crear_teclado_matematico(self.left_frame)

        # Panel Derecho: Pizarrón Matemático
        right_frame = tk.Frame(main_pane, bg="#121212")
        main_pane.add(right_frame, minsize=700)

        self.notebook = ttk.Notebook(right_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self.tab_formula = tk.Frame(self.notebook, bg=COLOR_PIZARRON)
        self.tab_procedimiento = tk.Frame(self.notebook, bg=COLOR_PIZARRON)

        self.notebook.add(self.tab_formula, text="  Fórmula Interactiva  ")
        self.notebook.add(self.tab_procedimiento, text="  Procedimiento Paso a Paso  ")

        self.crear_lienzos()

        # Establecer entrada por defecto e iniciar
        self.set_active_entry(self.entry_func, "Función f(x)", auto_open_kb=False)
        self.actualizar_todo()

    def crear_encabezado(self):
        header = tk.Frame(self.root, bg="#1E1E1E", pady=8)
        header.pack(fill="x")

        tk.Label(header, text="Cálculo Integral", font=("Helvetica", 16, "bold"), fg="#FFFFFF", bg="#1E1E1E").pack()
        tk.Label(header, text="Actividad 2 (A2) recuperación", font=("Helvetica", 11, "italic"), fg="#B0BEC5", bg="#1E1E1E").pack()
        tk.Label(header, text="Maestro: PEDRO MARCOS VELASCO BOLOM", font=("Helvetica", 10, "bold"), fg="#90A4AE", bg="#1E1E1E").pack(pady=2)

        frame_alumno = tk.Frame(header, bg="#263238", padx=10, pady=3, bd=1, relief="solid")
        frame_alumno.pack(pady=3)
        lbl_info = "Alumno: Carlos de Jesus Martinez Pineda   |   Grupo: 3-C   |   Matrícula: 253432"
        tk.Label(frame_alumno, text=lbl_info, font=("Helvetica", 9, "bold"), fg="#80DEEA", bg="#263238").pack()

    def crear_entradas_datos(self, parent):
        top_container = tk.Frame(parent, bg="#1E1E1E")
        top_container.pack(fill="x", side="top", pady=(0, 10))

        tk.Label(top_container, text="Parámetros de Entrada", font=("Helvetica", 12, "bold"), fg="#80DEEA", bg="#1E1E1E").pack(anchor="w", pady=(0, 8))

        # Selector de ejemplos
        f_ej = tk.Frame(top_container, bg="#1E1E1E")
        f_ej.pack(fill="x", pady=4)
        tk.Label(f_ej, text="Ejemplo rápido:", font=("Helvetica", 9), fg="#CCCCCC", bg="#1E1E1E").pack(side="left")
        
        self.combo_ejemplos = ttk.Combobox(f_ej, values=[
            "Personalizado",
            "1. f(x) = x^2  [0, 2], n=4",
            "2. f(x) = sin(x)  [0, π], n=6",
            "3. f(x) = exp(x)  [0, 1], n=4",
            "4. f(x) = x^3 - 2x  [1, 3], n=4"
        ], state="readonly", width=28)
        self.combo_ejemplos.current(1)
        self.combo_ejemplos.pack(side="right")
        self.combo_ejemplos.bind("<<ComboboxSelected>>", self.cargar_ejemplo)

        # Formulario
        f_grid = tk.Frame(top_container, bg="#1E1E1E")
        f_grid.pack(fill="x", pady=10)

        def on_change(event=None):
            self.actualizar_todo()

        # Función f(x)
        tk.Label(f_grid, text="Función f(x) =", font=("Consolas", 11, "bold"), fg="#FFFFFF", bg="#1E1E1E").grid(row=0, column=0, sticky="e", pady=6)
        self.entry_func = tk.Entry(f_grid, font=("Consolas", 11), bg="#2D2D2D", fg="#FFFFFF", insertbackground="white", width=22, relief="flat", bd=3)
        self.entry_func.grid(row=0, column=1, pady=6, padx=8)
        self.entry_func.insert(0, "x**2")

        # Límite a
        tk.Label(f_grid, text="Límite a =", font=("Helvetica", 10), fg="#FFFFFF", bg="#1E1E1E").grid(row=1, column=0, sticky="e", pady=6)
        self.entry_a = tk.Entry(f_grid, font=("Consolas", 10), bg="#2D2D2D", fg="#FFFFFF", insertbackground="white", width=22, relief="flat", bd=3)
        self.entry_a.grid(row=1, column=1, pady=6, padx=8)
        self.entry_a.insert(0, "0")

        # Límite b
        tk.Label(f_grid, text="Límite b =", font=("Helvetica", 10), fg="#FFFFFF", bg="#1E1E1E").grid(row=2, column=0, sticky="e", pady=6)
        self.entry_b = tk.Entry(f_grid, font=("Consolas", 10), bg="#2D2D2D", fg="#FFFFFF", insertbackground="white", width=22, relief="flat", bd=3)
        self.entry_b.grid(row=2, column=1, pady=6, padx=8)
        self.entry_b.insert(0, "2")

        # Intervalos n
        tk.Label(f_grid, text="Intervalos (n) =", font=("Helvetica", 10), fg="#FFFFFF", bg="#1E1E1E").grid(row=3, column=0, sticky="e", pady=6)
        self.entry_n = tk.Entry(f_grid, font=("Consolas", 10), bg="#2D2D2D", fg="#FFFFFF", insertbackground="white", width=22, relief="flat", bd=3)
        self.entry_n.grid(row=3, column=1, pady=6, padx=8)
        self.entry_n.insert(0, "4")

        # Vincular selección y eventos
        self.entries_dict = [
            (self.entry_func, "Función f(x)"),
            (self.entry_a, "Límite a"),
            (self.entry_b, "Límite b"),
            (self.entry_n, "Intervalos (n)")
        ]

        for entry, name in self.entries_dict:
            entry.bind("<FocusIn>", lambda e, w=entry, n=name: self.set_active_entry(w, n))
            entry.bind("<Button-1>", lambda e, w=entry, n=name: self.set_active_entry(w, n))
            entry.bind("<KeyRelease>", on_change)

        # Método
        tk.Label(f_grid, text="Método =", font=("Helvetica", 10), fg="#FFFFFF", bg="#1E1E1E").grid(row=4, column=0, sticky="e", pady=6)
        self.combo_metodo = ttk.Combobox(f_grid, values=["Suma de Riemann", "Regla del Trapecio", "Regla de Simpson", "Todas las opciones"], state="readonly", width=19)
        self.combo_metodo.current(0)
        self.combo_metodo.grid(row=4, column=1, pady=6, padx=8)
        self.combo_metodo.bind("<<ComboboxSelected>>", on_change)

    def set_active_entry(self, entry_widget, name, auto_open_kb=True):
        self.active_entry = entry_widget
        self.active_entry_name = name

        # Resaltar la casilla activa con borde cian
        for entry, _ in self.entries_dict:
            if entry == entry_widget:
                entry.config(bg="#383838", highlightbackground="#00ACC1", highlightcolor="#00ACC1", highlightthickness=2)
            else:
                entry.config(bg="#2D2D2D", highlightthickness=0)

        if hasattr(self, 'lbl_kb_title'):
            self.lbl_kb_title.config(text=f"Teclado Matemático  •  Editando: [{name}]")

        if auto_open_kb and not self.keyboard_visible:
            self.mostrar_teclado()

    def crear_teclado_matematico(self, parent):
        # Contenedor del teclado (inicialmente no empaquetado)
        self.kb_container = tk.Frame(parent, bg="#1E1E1E")

        # Barra superior del teclado
        top_kb_bar = tk.Frame(self.kb_container, bg="#263238", pady=4, padx=8)
        top_kb_bar.pack(fill="x")

        self.lbl_kb_title = tk.Label(top_kb_bar, text="Teclado Matemático  •  Editando: [Función f(x)]",
                                     font=("Helvetica", 9, "bold"), fg="#80DEEA", bg="#263238")
        self.lbl_kb_title.pack(side="left")

        btn_close = tk.Button(top_kb_bar, text="✕ Ocultar", font=("Helvetica", 9, "bold"),
                              bg="#C62828", fg="#FFFFFF", activebackground="#E53935", activeforeground="#FFFFFF",
                              relief="flat", bd=0, padx=8, command=self.ocultar_teclado)
        btn_close.pack(side="right")

        # Frame donde están los botones
        self.kb_frame = tk.Frame(self.kb_container, bg="#1E1E1E")
        self.kb_frame.pack(fill="both", expand=True, pady=6)

        filas_botones = [
            [('x', 'x'), ('x²', '**2'), ('xⁿ', '**'), ('√(', 'sqrt('), ('π', 'pi'), ('C', 'CLEAR')],
            [('sin(', 'sin('), ('cos(', 'cos('), ('tan(', 'tan('), ('exp(', 'exp('), ('ln(', 'log('), ('⌫', 'BACK')],
            [('(', '('), (')', ')'), ('+', '+'), ('-', '-'), ('*', '*'), ('/', '/')],
            [('7', '7'), ('8', '8'), ('9', '9'), ('4', '4'), ('5', '5'), ('6', '6')],
            [('1', '1'), ('2', '2'), ('3', '3'), ('0', '0'), ('.', '.'), ('=', 'CALC')]
        ]

        for r, fila in enumerate(filas_botones):
            for c, (texto, valor) in enumerate(fila):
                if valor in ['CLEAR', 'BACK']:
                    bg_color = "#C62828"
                elif valor == 'CALC':
                    bg_color = "#0288D1"
                elif texto in ['x', 'x²', 'xⁿ', '√(', 'π']:
                    bg_color = "#37474F"
                else:
                    bg_color = "#263238"

                btn = tk.Button(self.kb_frame, text=texto, font=("Consolas", 10, "bold"),
                                bg=bg_color, fg="#FFFFFF", activebackground="#4FC3F7", activeforeground="#000000",
                                relief="flat", bd=0, width=5, height=2,
                                command=lambda v=valor: self.press_key(v))
                btn.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")
                self.agregar_animacion_tecla(btn, bg_color)

            self.kb_frame.grid_columnconfigure(c, weight=1)
        for r in range(len(filas_botones)):
            self.kb_frame.grid_rowconfigure(r, weight=1)

    def agregar_animacion_tecla(self, boton, color_original):
        def on_enter(e):
            boton.config(bg="#00ACC1", fg="#FFFFFF")

        def on_leave(e):
            boton.config(bg=color_original, fg="#FFFFFF")

        def on_click(e):
            boton.config(bg="#FFB300")
            self.root.after(100, lambda: boton.config(bg="#00ACC1" if boton.winfo_containing(e.x_root, e.y_root) == boton else color_original))

        boton.bind("<Enter>", on_enter)
        boton.bind("<Leave>", on_leave)
        boton.bind("<Button-1>", on_click)

    def mostrar_teclado(self):
        if self.keyboard_visible or self.animating_keyboard:
            return

        self.keyboard_visible = True
        self.animating_keyboard = True
        self.kb_container.pack(fill="x", side="bottom", pady=(5, 0))

        # Animación de despliegue suave
        self.kb_container.config(height=1)
        self.kb_container.pack_propagate(False)
        self._animar_apertura(current_h=10, target_h=260)

    def _animar_apertura(self, current_h, target_h):
        if current_h < target_h:
            current_h += 30
            if current_h > target_h:
                current_h = target_h
            self.kb_container.config(height=current_h)
            self.root.after(15, lambda: self._animar_apertura(current_h, target_h))
        else:
            self.kb_container.pack_propagate(True)
            self.animating_keyboard = False

    def ocultar_teclado(self):
        if not self.keyboard_visible or self.animating_keyboard:
            return

        self.animating_keyboard = True
        self.kb_container.pack_propagate(False)
        self._animar_cierre(current_h=self.kb_container.winfo_height())

    def _animar_cierre(self, current_h):
        if current_h > 10:
            current_h -= 35
            if current_h < 10:
                current_h = 10
            self.kb_container.config(height=current_h)
            self.root.after(15, lambda: self._animar_cierre(current_h))
        else:
            self.kb_container.pack_forget()
            self.keyboard_visible = False
            self.animating_keyboard = False

    def press_key(self, val):
        if not self.active_entry:
            self.active_entry = self.entry_func

        curr_pos = self.active_entry.index(tk.INSERT)
        if val == 'BACK':
            if curr_pos > 0:
                self.active_entry.delete(curr_pos - 1)
        elif val == 'CLEAR':
            self.active_entry.delete(0, tk.END)
        elif val == 'CALC':
            pass
        else:
            self.active_entry.insert(curr_pos, val)

        self.active_entry.focus_set()
        self.actualizar_todo()

    def cargar_ejemplo(self, event=None):
        ej = self.combo_ejemplos.get()
        if "1." in ej:
            f, a, b, n = "x**2", "0", "2", "4"
        elif "2." in ej:
            f, a, b, n = "sin(x)", "0", "3.14159", "6"
        elif "3." in ej:
            f, a, b, n = "exp(x)", "0", "1", "4"
        elif "4." in ej:
            f, a, b, n = "x**3 - 2*x", "1", "3", "4"
        else:
            return

        self.entry_func.delete(0, tk.END); self.entry_func.insert(0, f)
        self.entry_a.delete(0, tk.END); self.entry_a.insert(0, a)
        self.entry_b.delete(0, tk.END); self.entry_b.insert(0, b)
        self.entry_n.delete(0, tk.END); self.entry_n.insert(0, n)
        self.actualizar_todo()

    def crear_lienzos(self):
        self.fig_form, self.ax_form = plt.subplots(figsize=(7, 6), facecolor=COLOR_PIZARRON)
        self.canvas_form = FigureCanvasTkAgg(self.fig_form, master=self.tab_formula)
        self.canvas_form.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.fig_proc, self.ax_proc = plt.subplots(figsize=(7, 6), facecolor=COLOR_PIZARRON)
        self.canvas_proc = FigureCanvasTkAgg(self.fig_proc, master=self.tab_procedimiento)
        self.canvas_proc.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def mostrar_mensaje_pizarrion(self, mensaje):
        self.ax_form.clear()
        self.ax_form.set_facecolor(COLOR_PIZARRON)
        self.ax_form.axis("off")
        self.ax_form.text(0.5, 0.5, mensaje, color=COLOR_TIZA_AMARILLA, fontsize=12, ha='center', va='center')
        self.canvas_form.draw()

        self.ax_proc.clear()
        self.ax_proc.set_facecolor(COLOR_PIZARRON)
        self.ax_proc.axis("off")
        self.canvas_proc.draw()

    def actualizar_todo(self, event=None):
        try:
            self._ejecutar_actualizacion()
        except Exception:
            pass

    def _ejecutar_actualizacion(self):
        self.ax_form.clear()
        self.ax_form.set_facecolor(COLOR_PIZARRON)
        self.ax_form.axis("off")

        self.ax_proc.clear()
        self.ax_proc.set_facecolor(COLOR_PIZARRON)
        self.ax_proc.axis("off")

        func_str = self.entry_func.get().strip()
        a_str = self.entry_a.get().strip()
        b_str = self.entry_b.get().strip()
        n_str = self.entry_n.get().strip()
        metodo = self.combo_metodo.get()

        # Validación
        try:
            a = float(eval(a_str.replace('pi', 'np.pi'), {"np": np, "pi": np.pi}))
            b = float(eval(b_str.replace('pi', 'np.pi'), {"np": np, "pi": np.pi}))
            n = int(n_str)
            if n <= 0:
                self.mostrar_mensaje_pizarrion("El intervalo (n) debe ser un entero mayor a 0.")
                return
        except Exception:
            self.mostrar_mensaje_pizarrion("Ingresa valores numéricos válidos en a, b y n.")
            return

        x_sym = sp.Symbol('x')
        try:
            expr_clean = func_str.replace('^', '**')
            expr = sp.sympify(expr_clean)
            f_np = sp.lambdify(x_sym, expr, modules=["numpy", "math"])
            latex_func = sp.latex(expr)
        except Exception:
            self.mostrar_mensaje_pizarrion("Escribiendo expresión matemática...")
            return

        dx = (b - a) / n

        # Renderizado en pizarrón
        self.ax_form.text(0.5, 0.92, "REPRESENTACIÓN DE LA FÓRMULA EN TIEMPO REAL", color=COLOR_TIZA_MENTA, fontsize=12, fontweight='bold', ha='center')

        # 1. Integral Definida
        str_int = f"$\\int_{{{a:.2f}}}^{{{b:.2f}}} \\left({latex_func}\\right) dx$"
        self.ax_form.text(0.5, 0.78, str_int, color=COLOR_TIZA_BLANCA, fontsize=16, ha='center')

        # 2. Paso Delta x
        str_dx = f"$\\Delta x = \\frac{{b - a}}{{n}} = \\frac{{{b:.2f} - ({a:.2f})}}{{{n}}} = {dx:.4f}$"
        self.ax_form.text(0.5, 0.64, str_dx, color=COLOR_TIZA_AMARILLA, fontsize=13, ha='center')

        y_pos = 0.46
        proc_text = ["PROCEDIMIENTO PASO A PASO:\n"]

        # CÁLCULOS SEGÚN EL MÉTODO
        if metodo in ["Suma de Riemann", "Todas las opciones"]:
            x_r = np.linspace(a, b, n, endpoint=False)
            y_r = np.array([float(f_np(val)) for val in x_r])
            val_r = np.sum(y_r * dx)

            str_r = f"Suma de Riemann: $Result = {val_r:.6f}$"
            self.ax_form.text(0.5, y_pos, str_r, color=COLOR_TIZA_BLANCA, fontsize=12, ha='center')
            y_pos -= 0.12

            proc_text.append("1. SUMA DE RIEMANN (Izquierda):")
            proc_text.append(f"   Puntos x_i = {[round(v, 3) for v in x_r]}")
            proc_text.append(f"   Evaluaciones f(x_i) = {[round(v, 3) for v in y_r]}")
            proc_text.append(f"   Resultado = {dx:.4f} * sum(f(x_i)) = {val_r:.6f}\n")

        if metodo in ["Regla del Trapecio", "Todas las opciones"]:
            x_t = np.linspace(a, b, n + 1)
            y_t = np.array([float(f_np(val)) for val in x_t])
            val_t = (dx / 2) * (y_t[0] + 2 * np.sum(y_t[1:-1]) + y_t[-1])

            str_t = f"Regla del Trapecio: $Result = {val_t:.6f}$"
            self.ax_form.text(0.5, y_pos, str_t, color=COLOR_TIZA_BLANCA, fontsize=12, ha='center')
            y_pos -= 0.12

            proc_text.append("2. REGLA DEL TRAPECIO:")
            proc_text.append(f"   Puntos x_i = {[round(v, 3) for v in x_t]}")
            proc_text.append(f"   Resultado = ({dx:.4f}/2) * [{y_t[0]:.2f} + 2({np.sum(y_t[1:-1]):.2f}) + {y_t[-1]:.2f}] = {val_t:.6f}\n")

        if metodo in ["Regla de Simpson", "Todas las opciones"]:
            n_s = n if n % 2 == 0 else n + 1
            dx_s = (b - a) / n_s
            x_s = np.linspace(a, b, n_s + 1)
            y_s = np.array([float(f_np(val)) for val in x_s])
            val_s = (dx_s / 3) * (y_s[0] + 4 * np.sum(y_s[1:-1:2]) + 2 * np.sum(y_s[2:-2:2]) + y_s[-1])

            str_s = f"Regla de Simpson (1/3): $Result = {val_s:.6f}$"
            self.ax_form.text(0.5, y_pos, str_s, color=COLOR_TIZA_BLANCA, fontsize=12, ha='center')

            proc_text.append("3. REGLA DE SIMPSON (1/3):")
            proc_text.append(f"   Subintervalos (n par) = {n_s}")
            proc_text.append(f"   Resultado = {val_s:.6f}\n")

        self.canvas_form.draw()

        self.ax_proc.text(0.05, 0.92, "\n".join(proc_text), color=COLOR_TIZA_BLANCA, fontsize=11,
                          ha='left', va='top', fontfamily='monospace')
        self.canvas_proc.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraIntegralesInteractiva(root)
    root.mainloop()