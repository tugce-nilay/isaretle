"""Random Forest ve MLP'yi karşılaştırır, en iyisini kaydeder."""
import argparse
import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score,
                             classification_report, f1_score)
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

parser = argparse.ArgumentParser()
parser.add_argument("--csv", default="features.csv")
parser.add_argument("--cap", type=int, default=800,
                    help="Harf başına en fazla bu kadar örnek kullan")
args = parser.parse_args()

out = Path("results")
out.mkdir(exist_ok=True)

df = pd.read_csv(args.csv)
print("Harf başına örnek sayısı (ham):")
print(df["label"].value_counts().sort_index().to_string())

df = pd.concat([g.sample(min(len(g), args.cap), random_state=42)
                for _, g in df.groupby("label")])
print(f"\nDengeleme sonrası toplam örnek: {len(df)}")

X, y = df.drop(columns="label"), df["label"]
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

models = {
    "RandomForest": RandomForestClassifier(n_estimators=150, random_state=42,
                                           n_jobs=-1, class_weight="balanced"),
    "MLP": MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=500, random_state=42),
}

results, preds = {}, {}
for name, model in models.items():
    model.fit(X_tr, y_tr)
    pred = model.predict(X_te)
    preds[name] = pred
    results[name] = {
        "accuracy": round(accuracy_score(y_te, pred), 4),
        "macro_f1": round(f1_score(y_te, pred, average="macro"), 4),
    }
    print(f"{name}: {results[name]}")

best = max(results, key=lambda n: results[n]["macro_f1"])
print(f"\nEn iyi model (makro F1'e göre): {best}")
print(classification_report(y_te, preds[best]))

fig, ax = plt.subplots(figsize=(10, 10))
ConfusionMatrixDisplay.from_predictions(y_te, preds[best], ax=ax, xticks_rotation=90)
ax.set_title(f"Karışıklık matrisi ({best})")
plt.tight_layout()
plt.savefig(out / "confusion_matrix.png", dpi=150)

summary = {"best_model": best, "cap_per_class": args.cap, "n_samples": len(df),
           "n_classes": int(y.nunique()), "n_train": len(X_tr), "n_test": len(X_te),
           "models": results}
(out / "metrics.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False),
                                  encoding="utf-8")

joblib.dump(models[best], "model.pkl", compress=3)
print("Kaydedildi: model.pkl, results/metrics.json, results/confusion_matrix.png")
