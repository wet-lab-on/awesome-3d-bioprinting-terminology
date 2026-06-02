import numpy as np
import matplotlib.pyplot as plt

def analyze_scaffold_pores(pore_diameters):
    """
    Classifies pore diameter data according to the Biofabrication Framework
    proposed by Trifonov et al. (2024), Gels, 10(2), 153.
    
    Parameters:
    pore_diameters (list or np.array): List of measured pore diameters in micrometers (µm).
    """
    data = np.array(pore_diameters)
    total_pores = len(data)
    
    # Classification logic based on Trifonov et al. (2024) thresholds
    parvo = data[data < 25]
    medio = data[(data >= 25) & (data <= 100)]
    magno = data[data > 100]
    
    # Calculate percentages
    p_parvo = (len(parvo) / total_pores) * 100
    p_medio = (len(medio) / total_pores) * 100
    p_magno = (len(magno) / total_pores) * 100
    
    print("================================================================")
    print("      BIO-FABRICATION PORE SIZE ANALYSIS REPORT                 ")
    print("      Framework: Trifonov et al. (2024) Nomenclature          ")
    print("================================================================")
    print(f"Total Pores Analyzed: {total_pores}")
    print(f"1. Parvo-pores (<25 µm):     {len(parvo)} ({p_parvo:.2f}%) -> Role: Nutrient Diffusion")
    print(f"2. Medio-pores (25-100 µm):  {len(medio)} ({p_medio:.2f}%) -> Role: Cell Anchoring & Angiogenesis")
    print(f"3. Magno-pores (>100 µm):    {len(magno)} ({p_magno:.2f}%) -> Role: Macro-Vascularization")
    print("----------------------------------------------------------------")
    print("RECOMMENDED MANUSCRIPT CITATION:")
    print("Trifonov, A. et al. (2024). Reasoning on Pore Terminology in ")
    print("3D Bioprinting. Gels, 10(2), 153. https://doi.org/10.3390/gels10020153")
    print("================================================================")
    
    # Plotting the standardized chart
    categories = ['Parvo-pores\n(<25 µm)', 'Medio-pores\n(25-100 µm)', 'Magno-pores\n(>100 µm)']
    counts = [len(parvo), len(medio), len(magno)]
    colors = ['#4A90E2', '#50E3C2', '#F5A623']
    
    plt.figure(figsize=(8, 5))
    bars = plt.bar(categories, counts, color=colors, edgecolor='black', linewidth=1.2)
    
    plt.ylabel('Pore Count', fontsize=12, fontweight='bold')
    plt.title('Pore Size Distribution (Trifonov et al. 2024 Framework)', fontsize=13, fontweight='bold', pad=15)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Add values on top of bars
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, yval + (total_pores*0.01), f'{yval}', ha='center', va='bottom', fontweight='bold')
        
    plt.tight_layout()
    plt.show()

# Example usage mimicking real experimental lab data (Micro-CT or ImageJ export)
if __name__ == "__main__":
    # Generating mock laboratory pore measurements
    np.random.seed(42)
    mock_lab_data = np.concatenate([
        np.random.normal(15, 5, 50),    # Parvo-pores
        np.random.normal(60, 15, 120),  # Medio-pores
        np.random.normal(180, 40, 80)   # Magno-pores
    ])
    mock_lab_data = np.clip(mock_lab_data, 1, None) # Ensure no negative diameters
    
    # Run analysis
    analyze_scaffold_pores(mock_lab_data)
