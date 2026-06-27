import matplotlib.pyplot as plt

# Your Data
exp_x = [80, 92, 78, 86, 65]
exp_y = [85.53, 95.13, 85.42, 90.90, 82.00] # Predicted values for those samples

augmented_data = [89.1, 88.3, 91.3, 92.9, 90.5, 90.7, 89.4, 85.6, 83.9, 92.2] # ... (rest of your 300)

plt.figure(figsize=(8, 6))

# 1. Plot the 300 augmented points as a background trend
plt.scatter([90]*len(augmented_data), augmented_data, color='lightgray', alpha=0.5, label='Augmented Data Distribution')

# 2. Plot your 5 experimental points as the "Ground Truth"
plt.scatter(exp_x, exp_y, color='red', marker='o', s=100, label='Experimental Validation')

# 3. Add the ideal y=x line
plt.plot([60, 100], [60, 100], 'k--', label='Ideal Prediction (y=x)')

plt.xlabel('Experimental Performance (%)')
plt.ylabel('Model Prediction (%)')
plt.title('Validation: Experimental Data vs. Augmented Model')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()