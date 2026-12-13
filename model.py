import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("traffic_dataset.csv")

# Select useful features
features = [
    "Vehicle Count",
    "Avg Speed (km/h)",
    "Vehicle Density (%)",
    "Volume to Saturation Lane Traffic ratio(%)",
    "FreeFlowSpeed (km/h)",
    "CI"
]

X = df[features]
y = df["Congestion Level"]

# Encode target labels (Low, Moderate, High → numbers)
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Check accuracy
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "traffic_model.pkl")
joblib.dump(le, "label_encoder.pkl")
