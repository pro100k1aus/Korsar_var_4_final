import pandas as pd
import numpy as np

# Читаем данные
df = pd.read_csv("result.dat", sep=r'\s+', skiprows=2, names=['Time', 'REV', 'QT', 'DP'], engine='python')
df['t'] = df['Time'] - 20.0
df = df[df['t'] >= 0]

# Выведем значения КОРСАР в ключевых точках
for t in [0, 10, 30, 90, 232]:
    row = df.iloc[(df['t'] - t).abs().idxmin()]
    print(f"t={t:3.0f} с | КОРСАР: REV={row['REV']:.4f}, QT={row['QT']:.4f}, DP={row['DP']/589467:.4f}")

# Сравним с экспериментом (относительные)
exp = {
    0:   (1.000, 1.000, 1.000),
    10:  (0.643, 0.643, 0.415),
    30:  (0.375, 0.375, 0.154),
    90:  (0.151, 0.160, 0.023),
    232: (0.000, 0.000, 0.000)
}
print("\nЭксперимент (относительные):")
for t, (rev, qt, dp) in exp.items():
    print(f"t={t:3.0f} с | REV={rev:.4f}, QT={qt:.4f}, DP={dp:.4f}")