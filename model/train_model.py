import xgboost as xgb
import pandas as pd
from sklearn.model_selection import train_test_split

# Dummy fraud dataset
data = pd.DataFrame({
    "amount": [100, 2000, 8000, 12000, 300, 9000, 400, 15000],
    "is_foreign": [0, 0, 1, 1, 0, 1, 0, 1],
    "fraud": [0, 0, 1, 1, 0, 1, 0, 1]
})

X = data[["amount", "is_foreign"]]
y = data["fraud"]

model = xgb.XGBClassifier(
    n_estimators=50,
    max_depth=3,
    learning_rate=0.1,
    eval_metric="logloss"
)

model.fit(X, y)

model.save_model("fraud_xgb.json")
print("✅ XGBoost model saved")
