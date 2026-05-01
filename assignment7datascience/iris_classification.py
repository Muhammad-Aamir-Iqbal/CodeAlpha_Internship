import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.datasets import load_iris

# Load Iris dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target

print("=== Iris Flower Classification ===\n")
print("Dataset Sample:")
print(df.head())
print("\nSpecies mapping: 0=Setosa, 1=Versicolor, 2=Virginica\n")

# Features and labels
X = df[iris.feature_names]
y = df["species"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
print("--- Model Evaluation ---\n")
print("Accuracy Score:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(y_test, predictions,
      target_names=iris.target_names))