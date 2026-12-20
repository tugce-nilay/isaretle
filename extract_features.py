"""Harf klasörlerindeki görüntülerden özellik CSV'si üretir."""
import argparse
import random
from pathlib import Path

import cv2
import pandas as pd

from features import create_hands, extract_from_bgr

LETTERS = set("ABCDEFGHIKLMNOPQRSTUVWXY")  # J ve Z hareketli, kapsam dışı
EXTS = {".jpg", ".jpeg", ".png"}

parser = argparse.ArgumentParser()
parser.add_argument("--data_dir", required=True, help="Harf klasörlerini içeren klasör")
parser.add_argument("--out", default="features.csv")
parser.add_argument("--per_class", type=int, default=400)
args = parser.parse_args()

random.seed(42)
hands = create_hands()
rows, stats = [], {}

for class_dir in sorted(Path(args.data_dir).iterdir()):
    label = class_dir.name.upper()
    if not class_dir.is_dir() or label not in LETTERS:
        continue
    files = [f for f in class_dir.rglob("*") if f.suffix.lower() in EXTS]
    random.shuffle(files)
    files = files[: args.per_class]
    found = 0
    for f in files:
        img = cv2.imread(str(f))
        if img is None:
            continue
        vec = extract_from_bgr(img, hands)
        if vec is not None:
            rows.append(list(vec) + [label])
            found += 1
    stats[label] = (found, len(files))
    print(f"{label}: el bulunan {found}/{len(files)}")

if not rows:
    raise SystemExit("Hiç el bulunamadı. data_dir yolunu ve klasör yapısını kontrol et.")

cols = [f"p{i}" for i in range(63)] + ["label"]
pd.DataFrame(rows, columns=cols).to_csv(args.out, index=False)
total_found = sum(a for a, _ in stats.values())
total = sum(b for _, b in stats.values())
print(f"Toplam tespit oranı: {total_found / total:.1%} ({total_found}/{total})")
print(f"Kaydedildi: {args.out}")
