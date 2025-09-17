import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ========== DEFINIÇÃO DA FUNÇÃO DE TRANSFERÊNCIA ==========
# Numerador: s^2 - 4s + 20
# Denominador: s^2 + 6s + 8
num_base = [1, -4, 20]
den = [1, 6, 8]  # raízes: -2 e -4 → todos estáveis ⇒ P = 0

k_values = [1.0, 1.5, 2.5]
omega = np.logspace(-2, 2, 800)
P = 0  # Nenhum polo no semiplano direito

# ========== FUNÇÕES AUXILIARES ==========
def nyquist_response(K):
    num = np.polymul(num_base, [K])  # multiplica o ganho
    system = signal.TransferFunction(num, den)
    _, H = signal.freqresp(system, omega)
    return H

def count_encirclements(H):
    # Mede variação de ângulo ao redor do ponto -1 + 0j
    angles = np.unwrap(np.angle(H - (-1)))
    delta_angle = angles[-1] - angles[0]
    return int(np.round(delta_angle / (2 * np.pi)))

# ========== PLOT ==========
fig, ax = plt.subplots(figsize=(8, 6))
ax.set_title("Diagrama de Nyquist - Exemplo do Print", fontsize=14)
ax.set_xlabel("Real Axis")
ax.set_ylabel("Imaginary Axis")
ax.axhline(0, color='gray', linewidth=0.8)
ax.axvline(0, color='gray', linewidth=0.8)
ax.grid(True, linestyle='--', alpha=0.5)
ax.plot(-1, 0, 'ro', label='Ponto Crítico (-1,0)')

colors = ['tab:blue', 'tab:orange', 'tab:green']

for idx, K in enumerate(k_values):
    H = nyquist_response(K)
    real = H.real
    imag = H.imag

    ax.plot(real, imag, label=f"K = {K}", color=colors[idx], linewidth=1.8)

    # Setas para direção da curva
    step = len(H) // 6
    for i in range(step, len(H) - step, step * 2):
        dx = real[i + step] - real[i]
        dy = imag[i + step] - imag[i]
        ax.arrow(real[i], imag[i], dx, dy,
                 shape='full', lw=0, length_includes_head=True,
                 head_width=0.2, color=colors[idx], alpha=0.6)

    # Análise de estabilidade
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
plt.xlim(-2, 6)
plt.ylim(-5, 5)
plt.tight_layout()
plt.show()
