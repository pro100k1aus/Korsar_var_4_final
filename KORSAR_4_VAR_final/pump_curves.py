import matplotlib.pyplot as plt
import numpy as np
import os

# --- Данные из спецификации V1000CT-1 (стр. 93-94) ---
# Группа 1: Аргумент q/w, Функция h/w^2 (Кривые 2, 4, 6, 8)
curve2_x = np.array([0.000, 0.161, 0.247, 0.315, 0.424, 0.500, 0.556, 0.610, 0.673, 0.736, 0.815, 0.904, 1.000])
curve2_y = np.array([-1.400, -1.100, -0.930, -0.780, -0.540, -0.350, -0.210, -0.080, 0.100, 0.260, 0.450, 0.730, 1.000])

curve4_x = np.array([-1.000, -0.767, -0.500, 0.000])
curve4_y = np.array([4.000, 2.940, 2.500, 1.760])

curve6_x = np.array([0.000, 0.041, 0.211, 0.324, 0.380, 0.473, 0.611, 0.865, 1.000])
curve6_y = np.array([1.760, 1.700, 1.530, 1.410, 1.340, 1.250, 1.110, 1.010, 1.000])

curve8_x = np.array([-1.000, -0.881, -0.730, -0.453, -0.368, 0.000])
curve8_y = np.array([-2.780, -2.620, -2.410, -2.030, -1.910, -1.400])

# Группа 2: Аргумент w/q, Функция h/q^2 (Кривые 1, 3, 5, 7)
curve1_x = np.array([0.000, 0.179, 0.304, 0.431, 0.582, 0.860, 0.966, 1.000])
curve1_y = np.array([1.560, 1.470, 1.420, 1.390, 1.350, 1.180, 1.080, 1.000])

curve3_x = np.array([-1.000, -0.823, -0.770, -0.720, -0.571, -0.450, -0.120, 0.000])
curve3_y = np.array([4.000, 2.300, 2.130, 2.130, 2.070, 1.920, 1.700, 1.560])

curve5_x = np.array([0.000, 0.077, 0.110, 0.150, 0.208, 0.250, 0.286, 0.333, 0.381, 0.730, 0.800, 1.000])
curve5_y = np.array([0.000, 0.080, 0.110, 0.150, 0.210, 0.250, 0.290, 0.330, 0.380, 0.730, 0.800, 1.000])

curve7_x = np.array([-1.000, -0.913, -0.839, -0.659, -0.570, -0.526, -0.475, -0.410, -0.327, -0.210, -0.119, -0.060, 0.000])
curve7_y = np.array([-2.780, -2.540, -2.330, -1.830, -1.580, -1.460, -1.320, -1.140, -0.910, -0.580, -0.330, -0.170, 0.000])

# Создаем папку pic, если ее нет
if not os.path.exists('pic'):
    os.makedirs('pic')

# ==========================================
# ГРАФИК 1: Только q/w и h/w^2 (синие линии)
# ==========================================
plt.figure(figsize=(8, 6))
plt.plot(curve2_x, curve2_y, 'b-', linewidth=2, label='Кривая 2')
plt.plot(curve4_x, curve4_y, 'b--', linewidth=2, label='Кривая 4')
plt.plot(curve6_x, curve6_y, 'b-.', linewidth=2, label='Кривая 6')
plt.plot(curve8_x, curve8_y, 'b:', linewidth=2, label='Кривая 8')

plt.title('Аргумент: z = q/w, Функция: h/w²', fontsize=14)
plt.xlabel('Аргумент z = q/w', fontsize=12)
plt.ylabel('Функция h/w²', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.xlim(-1.2, 1.2)
plt.ylim(-3.5, 4.5)
plt.tight_layout()
plt.savefig('pic/pump_head_qw.png', dpi=300)
plt.close()
print("Сохранен график 1 (q/w): pic/pump_head_qw.png")

# ==========================================
# ГРАФИК 2: Только w/q и h/q^2 (красные линии)
# ==========================================
plt.figure(figsize=(8, 6))
plt.plot(curve1_x, curve1_y, 'r-', linewidth=2, label='Кривая 1')
plt.plot(curve3_x, curve3_y, 'r--', linewidth=2, label='Кривая 3')
plt.plot(curve5_x, curve5_y, 'r-.', linewidth=2, label='Кривая 5')
plt.plot(curve7_x, curve7_y, 'r:', linewidth=2, label='Кривая 7')

plt.title('Аргумент: x = w/q, Функция: h/q²', fontsize=14)
plt.xlabel('Аргумент x = w/q', fontsize=12)
plt.ylabel('Функция h/q²', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.xlim(-1.2, 1.2)
plt.ylim(-3.5, 4.5)
plt.tight_layout()
plt.savefig('pic/pump_head_wq.png', dpi=300)
plt.close()
print("Сохранен график 2 (w/q): pic/pump_head_wq.png")

# ==========================================
# ГРАФИК 3: Все 8 линий вместе (синие и красные)
# ==========================================
fig, ax = plt.subplots(figsize=(10, 8))

# Синие (q/w)
ax.plot(curve2_x, curve2_y, color='blue', linestyle='-', linewidth=2, label='Кр.2: q/w, h/w²')
ax.plot(curve4_x, curve4_y, color='blue', linestyle='--', linewidth=2, label='Кр.4: q/w, h/w²')
ax.plot(curve6_x, curve6_y, color='blue', linestyle='-.', linewidth=2, label='Кр.6: q/w, h/w²')
ax.plot(curve8_x, curve8_y, color='blue', linestyle=':', linewidth=2, label='Кр.8: q/w, h/w²')

# Красные (w/q)
ax.plot(curve1_x, curve1_y, color='red', linestyle='-', linewidth=2, label='Кр.1: w/q, h/q²')
ax.plot(curve3_x, curve3_y, color='red', linestyle='--', linewidth=2, label='Кр.3: w/q, h/q²')
ax.plot(curve5_x, curve5_y, color='red', linestyle='-.', linewidth=2, label='Кр.5: w/q, h/q²')
ax.plot(curve7_x, curve7_y, color='red', linestyle=':', linewidth=2, label='Кр.7: w/q, h/q²')

ax.set_title('Полная характеристика: все 8 кривых', fontsize=14)
ax.set_xlabel('Безразмерный аргумент', fontsize=12)
ax.set_ylabel('Безразмерная функция', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.7)
ax.axhline(0, color='black', linewidth=1.0)
ax.axvline(0, color='black', linewidth=1.0)

# Легенда с полным описанием
ax.legend(loc='center left', bbox_to_anchor=(1, 0.5), fontsize=10)

ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-3.5, 4.5)
plt.tight_layout()
plt.savefig('pic/pump_head_all_combined.png', dpi=300, bbox_inches='tight')
plt.close()
print("Сохранен график 3 (все 8): pic/pump_head_all_combined.png")