import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def create_data(n_samples=1000):
    """
    Generates synthetic geophysical data (Vp, Density, Porosity) for three
    common sedimentary lithologies: Sandstone, Shale, and Limestone.

    Data is generated using a Normal (Gaussian) distribution based on typical 
    petrophysical parameters.

    Args:
        n_samples (int): The total number of data points to generate.
        
    Returns:
        pd.DataFrame: A DataFrame containing the generated features and the 
                      target lithology column.
    """
    types_rocks = ["Sandstone", "Shale", "Limestone"]
    
    target_column = np.random.choice(types_rocks, size=n_samples) 

    # P-wave Velocity (Vp, km/s)
    Vp_params = {'loc': [4.5, 5.2, 6.0], 'scale': [0.4, 0.3, 0.2]} 
    # Density (g/cm³)
    Density_params = {'loc': [2.2, 2.5, 2.8], 'scale': [0.15, 0.1, 0.1]}
    # Porosity (fractional, 0 to 1)
    Porosity_params = {'loc': [0.25, 0.10, 0.05], 'scale': [0.05, 0.03, 0.02]}

    feature_column = {
        'Vp': np.zeros(n_samples),
        'Density': np.zeros(n_samples),
        'Porosity': np.zeros(n_samples)
    }

    # Loop through each rock type to generate corresponding feature values
    for i, rock_type in enumerate(types_rocks):
        idx = (target_column == rock_type)
        count = np.sum(idx) 

        feature_column['Vp'][idx] = np.random.normal(
            loc=Vp_params['loc'][i], 
            scale=Vp_params['scale'][i], 
            size=count
        )

        feature_column['Density'][idx] = np.random.normal(
            loc=Density_params['loc'][i], 
            scale=Density_params['scale'][i], 
            size=count
        )
        
        feature_column['Porosity'][idx] = np.random.normal(
            loc=Porosity_params['loc'][i], 
            scale=Porosity_params['scale'][i], 
            size=count
        )
    df = pd.DataFrame(feature_column)
    df['Lithology'] = target_column

    return df
    
def visualize_data(df, save_file=None):
    """
    Generates a 1x3 subplot panel to visualize the relationship between all 
    three feature pairs, colored by Lithology.
    
    Args:
        df (pd.DataFrame): The synthetic data.
        save_file (str, optional): Filename to save the plot (e.g., 'plot.png'). 
                                   If None, the file is only displayed.
    """
    
    colors = {'Sandstone': '#FFC300', 'Shale': '#C70039', 'Limestone': '#581845'}
   
    plots_config = [
        ('Density', 'Vp', 'Bulk Density (g/cm³)', 'P-wave Velocity (Vp, km/s)'),
        ('Porosity', 'Vp', 'Porosity (frac.)', 'P-wave Velocity (Vp, km/s)'),
        ('Density', 'Porosity', 'Bulk Density (g/cm³)', 'Porosity (frac.)')
    ]
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle('Geophysical Cross-Plots: Separability by Lithology', fontsize=18)
    
    for ax, (x_col, y_col, x_label, y_label) in zip(axes, plots_config):
        
        for lithology, color in colors.items():
            subset = df[df['Lithology'] == lithology]
            ax.scatter(
                subset[x_col], 
                subset[y_col], 
                label=lithology, 
                color=color, 
                alpha=0.6, 
                edgecolors='w',
                linewidth=0.5
            )

        ax.set_title(f'{y_col} vs. {x_col}', fontsize=14)
        ax.set_xlabel(x_label, fontsize=11)
        ax.set_ylabel(y_label, fontsize=11)
        ax.grid(True, linestyle='--', alpha=0.6)
        
    axes[2].legend(title='Rock Type', loc='lower right')
    
    plt.tight_layout()
    
    if save_file:
        plt.savefig(save_file, dpi=300, bbox_inches='tight')

    plt.show()

if __name__ == '__main__':
    print("Generating 1000 synthetic data points...")
    
    synthetic_data = create_data(n_samples=1000)

    print("Data Head:")
    print(synthetic_data.head())

    plot_filename = 'geophysical_crossplots.png'
    visualize_data(synthetic_data, save_file=plot_filename)
    
    print(f"\nVisualization complete. A 3-panel cross-plot analysis has been generated, displayed, and saved as '{plot_filename}'.")