import pickle
import numpy as np
from sklearn.linear_model import LogisticRegression

X = np.array([
    [100, 0],
    [200, 0],
    [5000, 1],
    [9000, 1],
    [300, 0],
    [8000, 1]
])

y = [0, 0, 1, 1, 0, 1]

model = LogisticRegression()
model.fit(X, y)

with open("fraud_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ ML model trained")
