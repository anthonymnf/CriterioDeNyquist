import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ===== FUNÇÃO DE TRANSFERÊNCIA: G(s) = (s+2)/(s+1) =====
def G(s):
    return (s + 2) / (s + 1)

# ===== ENTRADA DO USUÁRIO =====
print("Escolha o caso para o caminho no plano-s:")
print("1 - Caminho NÃO envolve polo nem zero")
print("2 - Caminho ENVOLVE o polo (em s = -1)")
print("3 - Caminho ENVOLVE o zero (em s = -2)")

while True:
    escolha = input("Digite 1, 2 ou 3 e pressione Enter: ")
    if escolha in ['1', '2', '3']:
        escolha = int(escolha)
        break
    else:
        print("Entrada inválida. Por favor, digite 1, 2 ou 3.")

# ===== DEFINIÇÃO DO CAMINHO s_path DEPENDENDO DO CASO =====
theta = np.linspace(0, -2 * np.pi, 500)  # Sentido horário

if escolha == 1:
    center = 2  # longe de polos e zeros
    radius = 0.5
elif escolha == 2:
    center = -1  # centro em cima do polo
    radius = 1.0
elif escolha == 3:
    center = -2  # centro em cima do zero
    radius = 1.0

s_path = center + radius * np.exp(1j * theta)
g_path = G(s_path)

# ===== CONFIGURAÇÃO DO GRÁFICO ÚNICO =====
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_title("Princípio do Argumento: Caminhos no mesmo plano")
ax.set_xlabel("Parte Real")
ax.set_ylabel("Parte Imaginária")
ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)
ax.grid(True)
ax.axhline(0, color='gray', lw=0.5)
ax.axvline(0, color='gray', lw=0.5)

# Trajetória no plano-s
circle_line, = ax.plot([], [], 'r--', lw=2, label='Caminho no Plano-s (s)')
s_dot, = ax.plot([], [], 'ro')

# Trajetória mapeada G(s)
g_line, = ax.plot([], [], 'b-', lw=2, label='Imagem G(s)')
g_dot, = ax.plot([], [], 'bo')

# Zeros e Polos fixos
ax.plot(-2, 0, 'ko', label='Zero de G(s)')  # Zero em -2
ax.plot(-1, 0, 'kX', label='Polo de G(s)')  # Polo em -1

ax.legend()

# ===== ANIMAÇÃO =====
def update(frame):
    # Atualiza o caminho no plano-s
    circle_line.set_data(s_path[:frame].real, s_path[:frame].imag)
    s_dot.set_data([s_path[frame].real], [s_path[frame].imag])

    # Atualiza o caminho mapeado G(s)
    g_line.set_data(g_path[:frame].real, g_path[:frame].imag)
    g_dot.set_data([g_path[frame].real], [g_path[frame].imag])

    return circle_line, s_dot, g_line, g_dot

ani = FuncAnimation(fig, update, frames=len(s_path), interval=10, blit=True, repeat=False)

plt.tight_layout()
plt.show()
