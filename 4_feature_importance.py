"""
Step 4: Feature Importance Analysis
Analyzes which parameters most strongly affect yield
"""

import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

def analyze_feature_importance(model_path="best_model.pkl"):
    """Extract and visualize feature importance from trained model"""
    
    # Load model
    model = joblib.load(model_path)
    
    # Get feature names after preprocessing
    feature_names = model.named_steps["prep"].get_feature_names_out()
    
    # Get feature importances
    importances = model.named_steps["model"].feature_importances_
    
    # Create readable feature names
    readable_names = []
    for i, name in enumerate(feature_names):
        if "Scaffold" in name:
            readable_names.append(name.replace("cat__Scaffold_", "Scaffold: "))
        elif "Wall" in name:
            readable_names.append(name.replace("cat__Wall_", "Wall: "))
        elif "Radius" in name or i == len(feature_names) - 2:
            readable_names.append("Radius")
        elif "Light" in name or i == len(feature_names) - 1:
            readable_names.append("Light Penetration")
        else:
            readable_names.append(name)
    
    # Create DataFrame
    importance_df = pd.DataFrame({
        "Feature": readable_names,
        "Importance": importances
    }).sort_values("Importance", ascending=False)
    
    print("=" * 60)
    print("FEATURE IMPORTANCE ANALYSIS")
    print("=" * 60)
    print(importance_df.to_string(index=False))
    
    # Save results
    importance_df.to_csv("feature_importance.csv", index=False)
    print("\n[OK] Feature importance saved to 'feature_importance.csv'")
    
    return importance_df

if __name__ == "__main__":
    importance_df = analyze_feature_importance()
