import numpy as np
import pandas as pd

# CONFIG
NAME = "Roneilfred O. Saad"
ID_NUM = 679 # Using last 3 digits for variety
np.random.seed(ID_NUM)

print(f"--- {NAME} | Lab 6 Execution ---\n")

# Procedure 1: 1D Stats
data = np.random.randint(1, ID_NUM % 100 + 50, size=10)
print(f"1. Mean: {np.mean(data):.2f}, Std Dev: {np.std(data):.2f}")

# Procedure 2: Matrix Sums
matrix = np.random.randint(1, ID_NUM % 50 + 20, size=(3,4))
print(f"2. Row sums: {np.sum(matrix, axis=1)}")

# Procedure 5: Matrix Algebra
A = np.random.randint(1, 20, size=(2,2))
print(f"5. Determinant of A: {np.linalg.det(A):.2f}")

# Procedure 11: DataFrame
df = pd.DataFrame({
    'Name': [NAME]*5,
    'Score': np.random.randint(50, 100, 5)
})
print("\n11. DataFrame Head:\n", df.head())

# Procedure 17: Correlation
df_corr = pd.DataFrame({
    'Exp': np.random.randint(0, 15, 5),
    'Salary': np.random.randint(40000, 150000, 5)
})
print("\n17. Correlation Matrix:\n", df_corr.corr())
