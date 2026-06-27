"""
Step 6: Scaffold Design Optimization
Uses trained model to suggest optimal scaffold configurations
"""

import pandas as pd
import numpy as np
import joblib
from itertools import product

def optimize_scaffold_design(model_path="best_model.pkl"):
    """Find optimal scaffold configurations for maximum yield"""
    
    # Load model
    model = joblib.load(model_path)
    
    # Define parameter space
    scaffolds = ["PV", "Gyroid", "Hexagonal"]
    walls = ["Yes", "No"]
    radii = np.linspace(4.5, 6.0, 10)
    light_penetrations = np.linspace(0.60, 0.85, 10)
    
    # Generate all combinations
    combinations = []
    for scaffold, wall, radius, light in product(scaffolds, walls, radii, light_penetrations):
        combinations.append({
            "Scaffold": scaffold,
            "Wall": wall,
            "Radius": radius,
            "Light_Penetration": light
        })
    
    df_combinations = pd.DataFrame(combinations)
    
    # Predict yields
    predicted_yields = model.predict(df_combinations)
    df_combinations["Predicted_Yield"] = predicted_yields
    
    # Find top 10 configurations
    top_configs = df_combinations.nlargest(10, "Predicted_Yield")
    
    print("=" * 60)
    print("TOP 10 OPTIMIZED SCAFFOLD CONFIGURATIONS")
    print("=" * 60)
    print(top_configs.to_string(index=False))
    
    # Save results
    top_configs.to_csv("optimized_configurations.csv", index=False)
    print("\n[OK] Optimized configurations saved to 'optimized_configurations.csv'")
    
    # Summary statistics
    print("\n" + "=" * 60)
    print("OPTIMIZATION INSIGHTS")
    print("=" * 60)
    
    best_config = top_configs.iloc[0]
    print(f"\nBest Configuration:")
    print(f"  Scaffold Type:      {best_config['Scaffold']}")
    print(f"  Wall:               {best_config['Wall']}")
    print(f"  Radius:             {best_config['Radius']:.2f} mm")
    print(f"  Light Penetration:  {best_config['Light_Penetration']:.3f}")
    print(f"  Predicted Yield:    {best_config['Predicted_Yield']:.2f}%")
    
    # Analyze trends in top configurations
    print(f"\nTrends in Top 10 Configurations:")
    print(f"  Most common scaffold: {top_configs['Scaffold'].mode()[0]}")
    print(f"  Most common wall:     {top_configs['Wall'].mode()[0]}")
    print(f"  Avg radius:           {top_configs['Radius'].mean():.2f} mm")
    print(f"  Avg light penetration: {top_configs['Light_Penetration'].mean():.3f}")
    
    return top_configs

if __name__ == "__main__":
    top_configs = optimize_scaffold_design()
