"""
Step 5: Visualization and Graph Generation
Creates all figures for research paper
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 11

def create_all_visualizations():
    """Generate all research paper figures"""
    
    # Load data
    df = pd.read_csv("synthetic_dataset.csv")
    model = joblib.load("best_model.pkl")
    importance_df = pd.read_csv("feature_importance.csv")
    
    # Prepare test data for predictions
    X = df.drop("Yield", axis=1)
    y = df["Yield"]
    y_pred = model.predict(X)
    
    print("Generating visualizations...")
    
    # Figure 1: Yield vs Light Penetration
    plt.figure(figsize=(10, 6))
    plt.scatter(df["Light_Penetration"], df["Yield"], alpha=0.5, s=50)
    
    # Add trend line
    z = np.polyfit(df["Light_Penetration"], df["Yield"], 1)
    p = np.poly1d(z)
    plt.plot(df["Light_Penetration"], p(df["Light_Penetration"]), 
             "r--", linewidth=2, label=f'Trend: y={z[0]:.1f}x+{z[1]:.1f}')
    
    plt.xlabel("Light Penetration", fontsize=12)
    plt.ylabel("Yield (%)", fontsize=12)
    plt.title("Effect of Light Penetration on Reaction Yield", fontsize=14, fontweight='bold')
    plt.legend()
    plt.tight_layout()
    plt.savefig("figure1_yield_vs_light.png", dpi=300, bbox_inches='tight')
    print("[OK] Figure 1 saved: figure1_yield_vs_light.png")
    plt.close()
    
    # Figure 2: Scaffold Type Comparison
    plt.figure(figsize=(10, 6))
    sns.boxplot(x="Scaffold", y="Yield", data=df, palette="Set2")
    sns.stripplot(x="Scaffold", y="Yield", data=df, color='black', alpha=0.3, size=3)
    plt.xlabel("Scaffold Type", fontsize=12)
    plt.ylabel("Yield (%)", fontsize=12)
    plt.title("Yield Distribution Across Scaffold Types", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig("figure2_scaffold_comparison.png", dpi=300, bbox_inches='tight')
    print("[OK] Figure 2 saved: figure2_scaffold_comparison.png")
    plt.close()
    
    # Figure 3: Wall Effect
    plt.figure(figsize=(10, 6))
    sns.boxplot(x="Wall", y="Yield", data=df, palette="Set1")
    sns.stripplot(x="Wall", y="Yield", data=df, color='black', alpha=0.3, size=3)
    plt.xlabel("Wall Presence", fontsize=12)
    plt.ylabel("Yield (%)", fontsize=12)
    plt.title("Effect of Wall Presence on Reaction Yield", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig("figure3_wall_effect.png", dpi=300, bbox_inches='tight')
    print("[OK] Figure 3 saved: figure3_wall_effect.png")
    plt.close()
    
    # Figure 4: Feature Importance
    plt.figure(figsize=(10, 6))
    colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(importance_df)))
    plt.barh(importance_df["Feature"], importance_df["Importance"], color=colors)
    plt.xlabel("Importance", fontsize=12)
    plt.ylabel("Feature", fontsize=12)
    plt.title("Feature Importance in Yield Prediction", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig("figure4_feature_importance.png", dpi=300, bbox_inches='tight')
    print("[OK] Figure 4 saved: figure4_feature_importance.png")
    plt.close()
    
    # Figure 5: Predicted vs Actual Yield
    plt.figure(figsize=(10, 6))
    plt.scatter(y, y_pred, alpha=0.5, s=50)
    
    # Perfect prediction line
    min_val = min(y.min(), y_pred.min())
    max_val = max(y.max(), y_pred.max())
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2, label='Perfect Prediction')
    
    # Calculate R²
    from sklearn.metrics import r2_score
    r2 = r2_score(y, y_pred)
    
    plt.xlabel("Actual Yield (%)", fontsize=12)
    plt.ylabel("Predicted Yield (%)", fontsize=12)
    plt.title(f"Model Prediction Accuracy (R² = {r2:.3f})", fontsize=14, fontweight='bold')
    plt.legend()
    plt.tight_layout()
    plt.savefig("figure5_prediction_accuracy.png", dpi=300, bbox_inches='tight')
    print("[OK] Figure 5 saved: figure5_prediction_accuracy.png")
    plt.close()
    
    # Figure 6: Heatmap of parameter interactions
    plt.figure(figsize=(10, 8))
    
    # Create pivot table for heatmap
    pivot_data = df.groupby(['Scaffold', 'Wall'])['Yield'].mean().reset_index()
    pivot_table = pivot_data.pivot(index='Scaffold', columns='Wall', values='Yield')
    
    sns.heatmap(pivot_table, annot=True, fmt='.1f', cmap='YlOrRd', 
                cbar_kws={'label': 'Average Yield (%)'})
    plt.title("Average Yield by Scaffold Type and Wall Presence", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig("figure6_interaction_heatmap.png", dpi=300, bbox_inches='tight')
    print("[OK] Figure 6 saved: figure6_interaction_heatmap.png")
    plt.close()
    
    print("\n[OK] All visualizations generated successfully!")

if __name__ == "__main__":
    create_all_visualizations()
