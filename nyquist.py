import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from matplotlib.animation import FuncAnimation
from scipy import signal

# ========== DEFINIÇÃO DA FUNÇÃO DE TRANSFERÊNCIA ==========
num_base = [1, -4, 20]
den = [1, 6, 8]
k_values = [1.0, 1.5, 2.5]
omega = np.logspace(-2, 2, 800)
P = 0

# ========== FUNÇÕES AUXILIARES ==========
def nyquist_response(K):
    num = np.polymul(num_base, [K])
    system = signal.TransferFunction(num, den)
    _, H = signal.freqresp(system, omega)
    return H

def count_encirclements(H):
    angles = np.unwrap(np.angle(H - (-1)))
    delta_angle = angles[-1] - angles[0]
    return int(np.round(delta_angle / (2 * np.pi)))

# ========== PRÉ-CÁLCULOS ==========
nyquist_data = [nyquist_response(K) for K in k_values]
colors = ['tab:blue', 'tab:orange', 'tab:green']

# ========== FIGURA E EIXOS ==========
fig, ax = plt.subplots(figsize=(8, 6))
plt.subplots_adjust(bottom=0.2)

ax.set_title("Diagrama de Nyquist - Animação", fontsize=14)
ax.set_xlabel("Real Axis")
ax.set_ylabel("Imaginary Axis")
ax.axhline(0, color='gray', linewidth=0.8)
ax.axvline(0, color='gray', linewidth=0.8)
ax.grid(True, linestyle='--', alpha=0.5)
ax.plot(-1, 0, 'ro', label='Ponto Crítico (-1,0)')
ax.set_xlim(-2, 6)
ax.set_ylim(-5, 5)

# Elementos de animação
current_line, = ax.plot([], [], lw=2)
current_dot, = ax.plot([], [], 'o', color='black')
all_lines = []

# Botão de pausa
paused = False
def toggle(event):
    global paused
    paused = not paused

button_ax = plt.axes([0.4, 0.05, 0.2, 0.075])
pause_button = Button(button_ax, 'Pausar/Continuar')
pause_button.on_clicked(toggle)

# ========== ANIMAÇÃO ==========
frames_per_curve = len(omega)
total_frames = frames_per_curve * len(k_values)

def update(frame):
    global paused
    if paused:
        return current_line, current_dot

    k_idx = frame // frames_per_curve
    point_idx = frame % frames_per_curve

    if k_idx >= len(k_values):
        return current_line, current_dot

    H = nyquist_data[k_idx]
    K = k_values[k_idx]
    color = colors[k_idx]

    real = H[:point_idx + 1].real
    imag = H[:point_idx + 1].imag

    current_line.set_data(real, imag)
    current_line.set_color(color)
    current_dot.set_data(real[-1:], imag[-1:])
    current_dot.set_color(color)

    if point_idx == frames_per_curve - 1:
        # Final da curva
        ax.plot(H.real, H.imag, linestyle='-', color=color, linewidth=1.8, label=f"K = {K}")
        step = len(H) // 6
        for i in range(step, len(H) - step, step * 2):
            dx = H[i + step].real - H[i].real
            dy = H[i + step].imag - H[i].imag
            ax.arrow(H[i].real, H[i].imag, dx, dy,
                     shape='full', lw=0, length_includes_head=True,
                     head_width=0.2, color=color, alpha=0.6)

        # Estabilidade
        N = count_encirclements(H)
        Z = N + P
        if Z == 0:
            status = "Estável"
        elif Z > 0:
            status = "Instável"
        else:
            status = "Marginalmente Estável"
        print(f"K = {K:.1f}: N = {N}, P = {P}, Z = {Z} → {status}")

        ax.legend()

        if k_idx == len(k_values) - 1:
            ani.event_source.stop()  # Stop animation at end

    return current_line, current_dot

ani = FuncAnimation(fig, update, frames=total_frames, interval=5, blit=True)
plt.show()
