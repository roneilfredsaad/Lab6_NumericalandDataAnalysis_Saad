import pandas as pd
import numpy as np

# Student: Roneilfred O. Saad | ID: TUPM-25-0679
# Activity 6: Additional Exercise 1 - TypeScript Analysis

# 1. Load the dataset
df = pd.read_csv('programming_languages_popularity.csv')
df['Month'] = pd.to_datetime(df['Month'])

# 2. Select Assigned Language (Index 9 for ID 679)
all_langs = sorted([col for col in df.columns if col != 'Month'])
target_col = all_langs[9] 
print(f"Assigned Language: {target_col}")

# 3. Calculations
data = df[['Month', target_col]].copy()
# Month-to-month growth rate
data['Growth_Rate'] = data[target_col].pct_change() * 100
# 12-month rolling moving average
data['Moving_Avg'] = data[target_col].rolling(window=12).mean()

# 4. Phase Classification
# Thresholds: Growth > 5%, Decline < -5%
cond = [(data['Growth_Rate'] > 5), (data['Growth_Rate'] < -5)]
data['Phase'] = np.select(cond, ['Growth', 'Decline'], default='Stable')

# 5. Output Results
print("\n--- Language Growth Data ---")
print(data[['Month', target_col, 'Growth_Rate', 'Phase']].tail())

print("\n--- Statistical Summary ---")
print(data[target_col].describe())

# Key Metric
initial, final = data[target_col].iloc[0], data[target_col].iloc[-1]
overall_growth = ((final - initial) / initial) * 100
print(f"\nOverall Growth (2004-2024): {overall_growth:.2f}%")
