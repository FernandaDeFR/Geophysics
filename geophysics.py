import numpy as np
import matplotlib.pyplot as plt

def plot_earth_model(save_file=None):
    """
    Generates a simplified plot of the Earth's interior structure, showing
    P-wave Velocity and Density profiles versus depth.
    
    Args:
        save_file (str, optional): The filename to save the plot (e.g., 'earth_model.png'). 
                                   If None, the plot is only displayed.
    """
    
    layers = ["Sediments", "Lower Crust", "Upper Mantle"]
    layer_colors = {
        "Sediments": '#FFC300',      
        "Lower Crust": '#C70039',    
        "Upper Mantle": '#581845'    
    }
    
    depth_top = np.array([0, 10, 35])       # km
    depth_bottom = np.array([10, 35, 100])  # km
    velocity = np.array([3.0, 6.5, 8.0])    # km/s
    density = np.array([2.5, 2.8, 3.3])     # g/cm³

    fig, ax1 = plt.subplots(figsize=(7, 7))
    ax2 = ax1.twiny()

    for i in range(len(layers)):
        layer_name = layers[i]
        color = layer_colors[layer_name]
        
        ax1.fill_betweenx([depth_top[i], depth_bottom[i]], 0, velocity[i],
                          alpha=0.6, label=layer_name, color=color)
        
        ax2.fill_betweenx([depth_top[i], depth_bottom[i]], 0, density[i],
                          alpha=0.2, color=color)

    ax1.set_xlabel("P-wave Velocity (km/s)", color='#1f77b4')
    ax1.tick_params(axis='x', colors='#1f77b4')
    ax1.set_xlim(0, 9.0)
    
    ax2.set_xlabel("Density (g/cm³)", color='#d62728')
    ax2.tick_params(axis='x', colors='#d62728')
    ax2.set_xlim(2.0, 3.5)

    ax1.set_ylabel("Depth (km)")
    ax1.invert_yaxis()
    ax1.set_ylim(depth_bottom[-1], depth_top[0])

    plt.title("Simplified Earth Structure Model (0 - 100 km)", fontsize=14)
    ax1.legend(loc='lower left', title="Layer")
    ax1.grid(axis='y', linestyle='--', alpha=0.6)

    plt.tight_layout()
    
    if save_file:
        plt.savefig(save_file, dpi=300, bbox_inches='tight')
        print(f"Plot saved successfully as: {save_file}")

    plt.show()

if __name__ == '__main__':
    plot_earth_model(save_file='earth_structure_model.png')