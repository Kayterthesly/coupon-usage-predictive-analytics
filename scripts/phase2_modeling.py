# phase2_modeling.py
# Coupon Usage Predictive Modeling Workflow

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 1. Load dataset
data = pd.read_csv("../data/coupon_usage_clean_fixed.csv")

# 2. Define features and target
X = data.drop(columns=["redeemed"])   # features
y = data["redeemed"]                  # target (0/1)

# 3. Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 4. Initialize models
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
}

# 5. Train and evaluate
results = []
predictions_df = pd.DataFrame({"actual": y_test})

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]

    # Save metrics
    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred),
        "Recall": recall_score(y_test, y_pred),
        "F1": f1_score(y_test, y_pred)
    })

    # Save predictions (for Random Forest only)
    if name == "Random Forest":
        predictions_df["predicted"] = y_pred
        predictions_df["predicted_proba"] = y_proba

# 6. Export metrics
metrics_df = pd.DataFrame(results)
metrics_df.to_csv("../outputs/model_metrics.csv", index=False)

# 7. Export predictions
predictions_df.to_csv("../outputs/predictions.csv", index=False)

# 8. Export feature importance (Random Forest)
feature_importance = pd.DataFrame({
    "feature": X_train.columns,
    "importance": models["Random Forest"].feature_importances_
}).sort_values(by="importance", ascending=False)

feature_importance.to_csv("../outputs/feature_importance.csv", index=False)

print("Workflow complete. Metrics, predictions, and feature importance exported.")
