import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# ------------------------
# Load dataset
# ------------------------
df = pd.read_csv("crop_data.csv")

# ------------------------
# Features & Target
# ------------------------
X = df.drop("yield", axis=1)
y = df["yield"]

# ------------------------
# Categorical & Numerical Columns
# ------------------------
categorical_cols = [
    "crop",
    "soil_type",
    "irrigation_type",
    "fertilizer_type"
]

numerical_cols = [
    "area_hectare",
    "temperature",
    "humidity",
    "soil_moisture",
    "rainfall"
]

# ------------------------
# Preprocessing
# ------------------------
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("num", "passthrough", numerical_cols)
    ]
)

# ------------------------
# Improved ML Model
# ------------------------
model = RandomForestRegressor(
    n_estimators=300,
    max_depth=15,
    min_samples_split=5,
    random_state=42
)

# ------------------------
# Pipeline
# ------------------------
pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("model", model)
    ]
)

# ------------------------
# Train / Test Split
# ------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ------------------------
# Train Model
# ------------------------
pipeline.fit(X_train, y_train)

# ------------------------
# Evaluate
# ------------------------
y_pred = pipeline.predict(X_test)
r2 = r2_score(y_test, y_pred)

print("Model R2 Score:", r2)

# ------------------------
# Save Model
# ------------------------
with open("yield_model.pkl", "wb") as f:
    pickle.dump(pipeline, f)

print("yield_model.pkl saved successfully")