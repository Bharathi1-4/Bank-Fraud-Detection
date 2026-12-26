"""Educational fraud detection demo using synthetic transaction data."""
import csv
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

ROOT = Path(__file__).resolve().parent
FEATURES = ["amount", "hour", "transactions_24h", "account_age_days"]

def load_data():
    with (ROOT / "dataset" / "transactions.csv").open() as f:
        rows = list(csv.DictReader(f))
    X = [[float(row[k]) for k in FEATURES] for row in rows]
    y = [int(row["fraud"]) for row in rows]
    return X, y

def main():
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=150, class_weight="balanced",
                                   random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    result = ("Synthetic data: held-out test results\n"
              + f"Accuracy: {accuracy_score(y_test, pred):.3f}\n"
              + "Confusion matrix (rows=true, columns=predicted):\n"
              + str(confusion_matrix(y_test, pred)) + "\n"
              + classification_report(y_test, pred, target_names=["Normal", "Fraud"], zero_division=0))
    print(result)
    (ROOT / "results.txt").write_text(result)
    print("Example prediction (0=normal, 1=fraud):",
          model.predict([[25000, 2, 12, 20]])[0])

if __name__ == "__main__":
    main()
