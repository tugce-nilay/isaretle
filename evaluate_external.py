"""Eğitimde hiç görülmeyen ikinci veri setiyle modeli test eder."""
import argparse
import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score

parser = argparse.ArgumentParser()
parser.add_argument("--csv", required=True, help="İkinci veri setinden üretilen CSV")
parser.add_argument("--model", default="model.pkl")
args = parser.parse_args()

model = joblib.load(args.model)
df = pd.read_csv(args.csv)
df = df[df["label"].isin(model.classes_)]
pred = model.predict(df.drop(columns="label"))
acc = accuracy_score(df["label"], pred)
print(f"Bağımsız veri seti doğruluğu: {acc:.4f} ({len(df)} örnek)")

out = Path("results")
out.mkdir(exist_ok=True)
(out / "external_metrics.json").write_text(
    json.dumps({"accuracy": round(acc, 4), "n_samples": len(df)}, indent=2),
    encoding="utf-8")
fig, ax = plt.subplots(figsize=(10, 10))
ConfusionMatrixDisplay.from_predictions(df["label"], pred, ax=ax, xticks_rotation=90)
ax.set_title("Bağımsız veri seti karışıklık matrisi")
plt.tight_layout()
plt.savefig(out / "external_confusion_matrix.png", dpi=150)
