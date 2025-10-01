import tkinter as tk
from tkinter import ttk
from datetime import datetime

def iniciar_cuenta():
    y = int(combo_year.get())
    m = int(combo_month.get())
    d = int(combo_day.get())
    global FECHA_OBJETIVO
    FECHA_OBJETIVO = datetime(y, m, d)
    top.destroy()
    actualizar()

def calcular_restante():
    hoy = datetime.now()
    delta = FECHA_OBJETIVO - hoy
    dias_totales = delta.days
    semanas = dias_totales // 7
    dias = dias_totales % 7
    meses = dias_totales // 30  # cálculo aproximado
    return meses, semanas, dias

def actualizar():
    meses, semanas, dias = calcular_restante()
    texto = f"Faltan:\n{meses} meses\n{semanas} semanas\n{dias} días"
    label.config(text=texto)
    root.after(1000, actualizar)

# Ventana principal
root = tk.Tk()
root.title("Cuenta regresiva")
root.attributes("-fullscreen", True)
root.configure(bg="black")

# Texto del contador
label = tk.Label(root, text="", font=("Courier New", 80), fg="white", bg="black")
label.pack(expand=True)

# Botón salir con ESC
def salir(event=None):
    root.destroy()
root.bind("<Escape>", salir)

# Ventana emergente para seleccionar fecha
top = tk.Toplevel(root)
top.title("Selecciona la fecha objetivo")

años = list(range(datetime.now().year, datetime.now().year + 6))
meses = list(range(1, 13))
días = list(range(1, 32))

combo_year = ttk.Combobox(top, values=años, state="readonly")
combo_year.set(datetime.now().year)
combo_year.pack(padx=5, pady=5)

combo_month = ttk.Combobox(top, values=meses, state="readonly")
combo_month.set(datetime.now().month)
combo_month.pack(padx=5, pady=5)

combo_day = ttk.Combobox(top, values=días, state="readonly")
combo_day.set(datetime.now().day)
combo_day.pack(padx=5, pady=5)

btn = ttk.Button(top, text="Iniciar cuenta regresiva", command=iniciar_cuenta)
btn.pack(pady=10)

root.mainloop()

