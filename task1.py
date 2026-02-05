import pandas as pd
import matplotlib.pyplot as plt

# Load population dataset (skip metadata rows)
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Select population data for a single year (2020)
population_2020 = df['2020'].dropna()

# Create histogram
plt.figure(figsize=(8,5))
plt.hist(population_2020, bins=20, edgecolor='black')
plt.title('Distribution of Population Across Countries (2020)')
plt.xlabel('Population')
plt.ylabel('Number of Countries')

# Save output
plt.savefig("population_distribution_2020.png")

# Display plot
plt.show()
