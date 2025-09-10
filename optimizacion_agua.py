import sympy as sp
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider

# Variable simbólica que se utiliza en las derivadas
t = sp.Symbol('t')

# Parámetros iniciales
hora_max_init = 10       # Hora donde ocurre el máximo de hidratación (vértice en x)
nivel_max_init = 100     # Nivel máximo de hidratación alcanzado en % (vértice en y)
pendiente_init = -0.5    # "Apertura" de la parábola (qué tan rápido baja la hidratación)

# Función de hidratación (modelo parabólico en %)
def hidratacion_func(t, hora_max, nivel_max, pendiente):
    return pendiente * (t - hora_max)**2 + nivel_max

# Conversión de hora decimal a formato HH:MM
def decimal_a_hora(decimal):
    horas = int(decimal)
    minutos = int((decimal - horas) * 60)
    return f"{horas:02d}:{minutos:02d}"

# Rango de horas (0 a 24 → día completo)
t_vals = np.linspace(0, 24, 300)

# Crear figura
fig, ax = plt.subplots()
plt.subplots_adjust(left=0.1, bottom=0.35)

# Valores iniciales de la curva
f_vals = [hidratacion_func(val, hora_max_init, nivel_max_init, pendiente_init) for val in t_vals]
[line] = ax.plot(t_vals, f_vals, label="Nivel de hidratación (%)", color="blue")

# Calcular punto crítico inicial
f_expr = hidratacion_func(t, hora_max_init, nivel_max_init, pendiente_init)
df = sp.diff(f_expr, t)                          # primera derivada
d2f = sp.diff(df, t)                             # segunda derivada
critico = float(sp.solve(df, t)[0])
max_hidratacion = float(f_expr.subs(t, critico))

# Evaluar segunda derivada en el punto crítico
segunda_eval = float(d2f.subs(t, critico))       # <<<

# Clasificación del punto crítico
if segunda_eval < 0:
    tipo = "Máximo"
elif segunda_eval > 0:
    tipo = "Mínimo"
else:
    tipo = "Punto de inflexión"

opt_point = ax.scatter([critico], [max_hidratacion], color="red", s=80, label=f"Óptimo ({tipo})")

# Configuración de gráfico
ax.set_xlabel("Hora del día")
ax.set_ylabel("Nivel de hidratación (%)")
ax.set_ylim(0, 110)
ax.set_title(f"Optimización del consumo de agua\nHora óptima: {decimal_a_hora(critico)} ({tipo})")
ax.legend()
ax.grid(True)

# Sliders para modificar parámetros en vivo
ax_hora = plt.axes([0.1, 0.2, 0.65, 0.03])
ax_nivel = plt.axes([0.1, 0.15, 0.65, 0.03])
ax_pend = plt.axes([0.1, 0.1, 0.65, 0.03])

s_hora = Slider(ax_hora, 'Hora Máx', 0, 23.75, valinit=hora_max_init, valstep=0.25)  # pasos de 15 min
s_nivel = Slider(ax_nivel, 'Nivel Máx (%)', 50, 100, valinit=nivel_max_init)
s_pend = Slider(ax_pend, 'Pendiente', -2, -0.1, valinit=pendiente_init)

# Función para actualizar gráfica cuando cambias sliders
def update(val):
    hora_max = s_hora.val
    nivel_max = s_nivel.val
    pendiente = s_pend.val

    # Recalcular curva con nuevos parámetros
    f_vals = [hidratacion_func(tt, hora_max, nivel_max, pendiente) for tt in t_vals]
    line.set_ydata(f_vals)

    # Recalcular máximo
    f_expr = hidratacion_func(t, hora_max, nivel_max, pendiente)
    df = sp.diff(f_expr, t)
    d2f = sp.diff(df, t)  # <<< segunda derivada
    critico = float(sp.solve(df, t)[0])
    max_hidratacion = float(f_expr.subs(t, critico))
    segunda_eval = float(d2f.subs(t, critico))   # <<<

    if segunda_eval < 0:
        tipo = "Máximo"
    elif segunda_eval > 0:
        tipo = "Mínimo"
    else:
        tipo = "Punto de inflexión"

    # Actualizar punto óptimo
    opt_point.set_offsets([[critico, max_hidratacion]])
    opt_point.set_label(f"Óptimo ({tipo})")

    # Actualizar título con hora en formato HH:MM
    ax.set_title(f"Optimización del consumo de agua\nHora óptima: {decimal_a_hora(critico)} ({tipo})")

    ax.legend()
    fig.canvas.draw_idle()

# Conectar sliders a la función de actualización
s_hora.on_changed(update)
s_nivel.on_changed(update)
s_pend.on_changed(update)

plt.show()
