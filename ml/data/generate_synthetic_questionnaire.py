import random
import csv
import numpy as np
from pathlib import Path

random.seed(42)
np.random.seed(42)

outdir = Path("ml/data")
outdir.mkdir(parents=True, exist_ok=True)
outfile = outdir / "raw_questionnaire.csv"

headers = ["id","age","gender","q1","q2","q3","q4","q5","label"]

def synth_label(age, q_sum, noise=0.0):
    # simple rule-based mapping to labels 1..5:
    # higher total score -> worse (higher label). Age adds small effect.
    score = q_sum + (age - 50) * 0.02 + noise
    if score <= 2.5:
        return 1
    if score <= 5.0:
        return 2
    if score <= 7.0:
        return 3
    if score <= 9.0:
        return 4
    return 5

rows = []
for i in range(1, 101):  # 100 samples
    age = int(np.clip(np.random.normal(68, 8), 50, 90))
    gender = random.choice(["M","F"])
    # questionnaire responses 0..4 (e.g., 0=best, 4=worst) for 5 items
    qs = [int(np.clip(int(np.random.poisson(1.5)), 0, 4)) for _ in range(5)]
    q_sum = sum(qs)
    noise = np.random.normal(0, 0.5)
    label = synth_label(age, q_sum, noise=noise)
    rows.append([i, age, gender, qs[0], qs[1], qs[2], qs[3], qs[4], label])

with open(outfile, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(headers)
    w.writerows(rows)

print(f"Wrote synthetic dataset to {outfile} ({len(rows)} rows)")
