import pandas as pd

# Step 1: Create Series
city_data = {"Mumbai": 125000, "Delhi": 115000, "Pune": 48000, "Chennai": None, "Kolkata": 98000}
population = pd.Series(city_data)

print("Original Data:")
print(population)
print("-" * 40)

# Step 2: Handle Missing Values
population = population.fillna(0)
print("After Filling Missing Values:")
print(population)
print("-" * 40)

# Step 3: Find Highest and Lowest Population
print("Highest Population:", population.max())
print("Lowest Population:", population.min())
print("-" * 40)

# Step 4: Increase all population by 10,000
population = population + 10000
print("After Increasing by 10,000:")
print(population)
print("-" * 40)

# Step 5: Show cities with population > 50,000
print("Cities with Population > 50,000:")
print(population[population > 50000])