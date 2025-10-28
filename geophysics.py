import numpy as np
import matplotlib.pyplot as plt

# Define layers
layers = ["Sedimentos", "Crosta inferior", "Manto superior"]
depth_top = np.array([0, 10, 35])       # km
depth_bottom = np.array([10, 35, 100])  # km
velocity = np.array([3.0, 6.5, 8.0])    # km/s
density = np.array([2.5, 2.8, 3.3])     # g/cm³

# Plot model
fig, ax1 = plt.subplots(figsize=(6, 6))
ax2 = ax1.twiny()

for i in range(len(layers)):
    ax1.fill_betweenx([depth_top[i], depth_bottom[i]], 0, velocity[i],
                      alpha=0.3, label=layers[i])
    ax2.fill_betweenx([depth_top[i], depth_bottom[i]], 0, density[i],
                      alpha=0.1)

ax1.set_xlabel("Velocidade (km/s)")
ax1.set_ylabel("Profundidade (km)")
ax1.invert_yaxis()
ax1.legend()
ax2.set_xlabel("Densidade (g/cm³)")
plt.title("Modelo Simplificado da Estrutura da Terra")
plt.show()
