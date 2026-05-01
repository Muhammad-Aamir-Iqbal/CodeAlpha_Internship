import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

df = pd.read_csv("credit_data.csv")

# Feature engineering
df["debt_income_ratio"] = df["debt"] / df["income"]

X = df[["income", "debt", "payment_history", "debt_income_ratio"]]
y = df["creditworthy"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\n--- Credit Scoring Model ---\n")
print(classification_report(y_test, predictions))
print("ROC-AUC Score:", roc_auc_score(y_test, predictions))