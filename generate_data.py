import pandas as pd
import numpy as np

np.random.seed(42)

# Number of samples
n = 200

# Categories
crops = ["Rice", "Wheat", "Maize", "Cotton"]
soils = ["Loamy", "Sandy", "Clay"]
irrigation = ["Drip", "Sprinkler", "Flood"]
fertilizers = ["Urea", "DAP", "NPK", "Organic"]

# Base input data
data = {
    "crop": np.random.choice(crops, n),
    "soil_type": np.random.choice(soils, n),
    "irrigation_type": np.random.choice(irrigation, n),
    "fertilizer_type": np.random.choice(fertilizers, n),
    "area_hectare": np.round(np.random.uniform(0.5, 5.0, n), 2),
    "temperature": np.random.randint(20, 40, n),
    "humidity": np.random.randint(30, 80, n),
    "soil_moisture": np.random.randint(30, 70, n),
    "rainfall": np.random.randint(20, 150, n)
}

# Yield logic (intelligent + realistic)
base_yield = {
    "Rice": 500,
    "Wheat": 450,
    "Maize": 480,
    "Cotton": 420
}

soil_factor = {
    "Loamy": 1.1,
    "Sandy": 0.9,
    "Clay": 1.0
}

fertilizer_factor = {
    "Urea": 1.0,
    "DAP": 1.1,
    "NPK": 1.2,
    "Organic": 0.95
}

irrigation_factor = {
    "Drip": 1.2,
    "Sprinkler": 1.1,
    "Flood": 1.0
}

yield_values = []

for i in range(n):
    y = base_yield[data["crop"][i]]
    y *= soil_factor[data["soil_type"][i]]
    y *= fertilizer_factor[data["fertilizer_type"][i]]
    y *= irrigation_factor[data["irrigation_type"][i]]
    y += data["rainfall"][i] * 0.5
    y += data["soil_moisture"][i] * 2
    y += np.random.normal(0, 20)  # noise
    yield_values.append(int(y))

data["yield"] = yield_values

# Save dataset
df = pd.DataFrame(data)
df.to_csv("crop_data.csv", index=False)

print("Enhanced crop_data.csv generated successfully")