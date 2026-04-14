import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")
print("=== Введення параметрів ===")
try:
    m = int(input("Введіть значення M (рядки матриці): "))
    n = int(input("Введіть значення N (номер варіанту): "))
    k = int(input("Введіть значення K: "))
    l = int(input("Введіть значення L (стовпці матриці): "))
except ValueError:
    print("Некоректне введення! Використані значення за замовчуванням: M=4, N=5, K=5, L=6")
    m, n, k, l = 4, 5, 5, 6
print("\n--- Завдання 1 ---")
matrix_1 = np.where(np.eye(m, n, dtype=bool), -1.0, 0.5)
print("Матриця 1:\n", matrix_1)
print("\n--- Завдання 2 ---")
if m >= 2 and n >= 3:
    submatrix = matrix_1[0:2, 1:3]
    print("Підматриця (з індексами [[0, 1], [1, 2]]):\n", submatrix)
else:
    print("Розмір матриці занадто малий для цього зрізу.")
print("\n--- Завдання 3 ---")
arr1 = np.array([10, 20, 30, 40, 50, 60])
indices = np.array([1, 3, 5])
print(f"Початковий масив: {arr1}")
print(f"Індекси для вибору: {indices}")
print("Результат:\n", arr1[indices])
print("\n--- Завдання 4 ---")
threshold = 25
print(f"Елементи, що більші за {threshold}:\n", arr1[arr1 > threshold])
print("\n--- Завдання 5 ---")
matrix_5 = np.where(np.fliplr(np.eye(k, dtype=bool)), n, 0)
print("Матриця 5 (побічна діагональ):\n", matrix_5)
print("\n--- Завдання 6 ---")
matrix_6 = np.zeros((7, 7), dtype=int)
y, x = np.ogrid[0:7, 0:7]
mask = np.abs(x - 3) + np.abs(y - 3) == 3
matrix_6[mask] = n
print("Матриця 6 (ромб):\n", matrix_6)
print("\n--- Завдання 7 ---")
matrix_7 = np.zeros((k, k), dtype=int)
matrix_7[1::2, ::2] = n
matrix_7[::2, 1::2] = n
print("Матриця 7 (шаховий порядок):\n", matrix_7)
print("\n--- Завдання 8 ---")
arr_8 = np.random.uniform(0, n * 10, k)
arr_norm = (arr_8 - arr_8.min()) / (arr_8.max() - arr_8.min())
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.bar(range(k), arr_8, color='steelblue')
ax1.set_title("Початковий масив")
ax2.bar(range(k), arr_norm, color='seagreen')
ax2.set_title("Нормалізований масив [0, 1]")
fig1.tight_layout()
print("\n--- Завдання 9 ---")
img = np.random.randint(0, 256, (k, l))
print("Оригінальна матриця:\n", img)
smoothed = img.copy().astype(float)
if k >= 3 and l >= 3:
    smoothed[1:-1, 1:-1] = (
        img[:-2, :-2] + img[:-2, 1:-1] + img[:-2, 2:] +
        img[1:-1, :-2] + img[1:-1, 1:-1] + img[1:-1, 2:] +
        img[2:, :-2] + img[2:, 1:-1] + img[2:, 2:]
    ) / 9.0
    print("Згладжена матриця:\n", np.round(smoothed, 1))
else:
    print("Матриця замала для застосування вікна 3x3.")
print("\n--- Завдання 10 ---")
x1 = np.linspace(-1.428, -1, 500)
with np.errstate(invalid='ignore', divide='ignore'):
    val1 = 1 / np.tan(7 * x1) - np.arccos(0.7 * x1)
    y1 = np.where(val1 >= 0, np.sqrt(val1), np.nan)
y1 = np.sqrt(1 / np.tan(7 * x1) - np.arccos(0.7 * x1))
x2_part1 = np.linspace(0.501, 0.99, 100)
x2_part2 = np.linspace(1.01, 4.99, 300)
x2_part3 = np.linspace(5.01, 10, 300)
def func_2(x_val):
    return np.cos(x_val) / ((x_val - 5) * np.log10(2 * x_val - 1))
y2_1 = func_2(x2_part1)
y2_2 = func_2(x2_part2)
y2_3 = func_2(x2_part3)
fig2 = plt.figure(figsize=(10, 6))
plt.plot(x1, y1, 'b-', label='y(x) при x ≤ -1')
plt.plot(x2_part1, y2_1, 'r-', label='y(x) при x > 0')
plt.plot(x2_part2, y2_2, 'r-')
plt.plot(x2_part3, y2_3, 'r-')
plt.ylim(-15, 15)
plt.axhline(0, color='black', linewidth=0.8, linestyle='--')
plt.axvline(0, color='black', linewidth=0.8, linestyle='--')
plt.title("Графік кусочно-заданої функції", fontsize=14)
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True, alpha=0.5)
plt.show()
