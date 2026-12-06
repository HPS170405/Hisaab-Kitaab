import json
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("balls.csv")
FEATURES = ["over_frac", "wkts_frac", "crr", "rrr", "is_pp", "is_death"]
CLASSES = ["0", "1", "2", "3", "4", "6", "W"]

df["label"] = df["label"].astype(str)
train_df = df[df["year"] < 2019].copy()
test_df = df[df["year"] >= 2019].copy()

X_train = train_df[FEATURES].to_numpy(dtype=np.float64)
y_train = train_df["label"].to_numpy()
X_test = test_df[FEATURES].to_numpy(dtype=np.float64)
y_test = test_df["label"].to_numpy()

print(f"Train rows (year < 2019): {len(train_df)}, Test rows (year >= 2019): {len(test_df)}")

# Baseline: empirical class frequencies from training set
class_counts = train_df["label"].value_counts()
base_probs = np.array([class_counts.get(c, 0) / len(train_df) for c in CLASSES], dtype=np.float64)
base_probs = np.clip(base_probs, 1e-12, 1.0)
base_probs /= base_probs.sum()
baseline_preds = np.tile(base_probs, (len(test_df), 1))
baseline_ll = log_loss(y_test, baseline_preds, labels=CLASSES)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

clf = LogisticRegression(
    C=1.0,
    max_iter=1000,
    solver="lbfgs",
)
clf.fit(X_train_s, y_train)

# Ensure class ordering matches CLASSES
model_classes = list(clf.classes_)
idx_order = [model_classes.index(c) for c in CLASSES]

probs_test = clf.predict_proba(X_test_s)[:, idx_order]
model_ll = log_loss(y_test, probs_test, labels=CLASSES)

print(f"\nBaseline Log Loss (prior): {baseline_ll:.6f}")
print(f"Model Log Loss (LogReg):   {model_ll:.6f}")
print(f"Improvement:               {baseline_ll - model_ll:+.6f}")
assert model_ll < baseline_ll, "Model log loss must beat baseline!"

print("\nCalibration Table (Test Set >= 2019):")
print(f"{'Outcome':<8} | {'Pred Mean':>10} | {'Actual':>10} | {'Diff':>10}")
print("-" * 46)
for i, c in enumerate(CLASSES):
    pred_mean = float(probs_test[:, i].mean())
    actual_mean = float((y_test == c).mean())
    print(f"{c:<8} | {pred_mean:>10.4f} | {actual_mean:>10.4f} | {pred_mean - actual_mean:>+10.4f}")

# Calibration by phase for wicket rate
w_idx = CLASSES.index("W")
print("\nWicket Rate Calibration by Phase (Test Set >= 2019):")
for name, mask in [
    ("Powerplay (ov 0-5)", test_df["is_pp"] == 1),
    ("Middle (ov 6-14)", (test_df["is_pp"] == 0) & (test_df["is_death"] == 0)),
    ("Death (ov 15-19)", test_df["is_death"] == 1),
]:
    pm = float(probs_test[mask.to_numpy(), w_idx].mean())
    am = float((y_test[mask.to_numpy()] == "W").mean())
    print(f"  {name:<22}: pred={pm:.4f}, actual={am:.4f}")

model_out = {
    "classes": CLASSES,
    "features": FEATURES,
    "mean": [round(float(x), 8) for x in scaler.mean_],
    "scale": [round(float(x), 8) for x in scaler.scale_],
    "coef": [[round(float(v), 8) for v in clf.coef_[idx_order[i]]] for i in range(len(CLASSES))],
    "intercept": [round(float(clf.intercept_[idx_order[i]]), 8) for i in range(len(CLASSES))],
    "metrics": {
        "train_rows": int(len(train_df)),
        "test_rows": int(len(test_df)),
        "baseline_log_loss": round(float(baseline_ll), 6),
        "model_log_loss": round(float(model_ll), 6),
    },
}

with open("model.json", "w", encoding="utf-8") as f:
    json.dump(model_out, f, indent=2)

print("\nSaved model.json successfully.")
