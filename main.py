import numpy as np
import matplotlib.pyplot as plt

VARIANT_N = 4
R_MAX = 3 * np.sqrt(3) / 2  # ≈ 2.598

print("="*70)
print(f"ЛАБОРАТОРНАЯ РАБОТА: ЛОГИСТИЧЕСКОЕ ОТОБРАЖЕНИЕ")
print(f"ВАРИАНТ N = {VARIANT_N}: g(x) = rx(1-x)(2-x)")
print(f"Диапазон r: [0, {R_MAX:.4f}]")
print("="*70)

# ОПРЕДЕЛЕНИЯ ФУНКЦИЙ

def logistic_map(x, r):
    """Стандартное логистическое отображение"""
    return r * x * (1 - x)

def g_variant(x, r, N):
    """Функция отображения по варианту"""
    return r * x * (1 - x) * (2 - x)

def iterate_map(f, x0, r, n_iterations, variant_N=None):
    """Итерация отображения"""
    trajectory = [x0]
    x = x0
    for _ in range(n_iterations):
        if variant_N is None:
            x = f(x, r)
        else:
            x = f(x, r, variant_N)
        trajectory.append(x)
    return np.array(trajectory)

# EASY LEVEL


print("\n" + "="*70)
print("EASY LEVEL")
print("="*70)

print("\n1. ДОКАЗАТЕЛЬСТВО")
print("   Доказано по индукции (см. отчёт)")

print("\n2. ВЛИЯНИЕ ПАРАМЕТРА r НА ОТОБРАЖЕНИЕ:")
print("   - При малых r (< 1): функция слабо выпукла, max < 0.25")
print("   - При r ≈ 2-3: функция достигает больших значений")
print("   - При r ≈ 4: функция может достигать 1")

def plot_mapping_function(r_values, variant_N=None, title_suffix=""):
    """Построение графиков отображения"""
    x = np.linspace(0, 1, 1000)

    fig, axes = plt.subplots(1, len(r_values), figsize=(5*len(r_values), 4))
    if len(r_values) == 1:
        axes = [axes]

    for idx, r in enumerate(r_values):
        if variant_N is None:
            y = logistic_map(x, r)
            label = f'Логистическое, r={r:.2f}'
        else:
            y = g_variant(x, r, variant_N)
            label = f'N={variant_N}, r={r:.2f}'

        axes[idx].plot(x, y, 'b-', linewidth=2.5, label=label)
        axes[idx].plot(x, x, 'k--', alpha=0.5, linewidth=1.5, label='y=x')
        axes[idx].set_xlabel('$x_n$', fontsize=13)
        axes[idx].set_ylabel('$x_{n+1}$', fontsize=13)
        axes[idx].set_title(f'r = {r:.2f}', fontsize=14, fontweight='bold')
        axes[idx].legend(fontsize=10)
        axes[idx].grid(True, alpha=0.3)
        axes[idx].set_xlim(0, 1)

    plt.suptitle(title_suffix, fontsize=15, fontweight='bold')
    plt.tight_layout()
    plt.show()

print("\n   График для логистического отображения:")
plot_mapping_function([0.5, 1.5, 2.5, 3.5], title_suffix="Логистическое отображение")

print("\n3. СРАВНЕНИЕ С ВАРИАНТОМ N=4:")
print(f"   g(x) = rx(1-x)(2-x) имеет похожую параболическую форму,")
print(f"   но с другой точкой максимума и другим диапазоном r")

plot_mapping_function([0.5, 1.0, 1.5, 2.0], variant_N=VARIANT_N,
                      title_suffix=f"Вариант N={VARIANT_N}: g(x)=rx(1-x)(2-x)")

# NORMAL LEVEL

print("\n" + "="*70)
print("NORMAL LEVEL")
print("="*70)

print("\n1. НЕПОДВИЖНЫЕ ТОЧКИ ЛОГИСТИЧЕСКОГО ОТОБРАЖЕНИЯ:")
print("   x* = rx*(1-x*)")
print("   x1* = 0")
print("   x2* = (r-1)/r = 1 - 1/r  (при r ≠ 0)")
print("\n2. При r ∈ (0,1]: одна неподвижная точка x*=0")
print("   При r > 1: две неподвижные точки")
print("   Максимум: 2 неподвижные точки (квадратное уравнение)")

print(f"\n3. НЕПОДВИЖНЫЕ ТОЧКИ ДЛЯ ВАРИАНТА N={VARIANT_N}:")
print("   g(x) = rx(1-x)(2-x) = x")
print("   x1* = 0")
print("   Для остальных: r(1-x)(2-x) = 1")
print("   rx^2 - 3rx + 2r - 1 = 0")
print("   x* = [3r ± √(r^2 + 4r)] / (2r)")

def find_fixed_points_variant4(r):
    """Неподвижные точки для N=4"""
    fps = [0]
    if r > 0:
        discriminant = r**2 + 4*r
        if discriminant >= 0:
            sqrt_d = np.sqrt(discriminant)
            x2 = (3*r + sqrt_d) / (2*r)
            x3 = (3*r - sqrt_d) / (2*r)
            if 0 < x2 < 2:
                fps.append(x2)
            if 0 < x3 < 2:
                fps.append(x3)
    return sorted(fps)

print("\nПримеры неподвижных точек для N=4:")
for r in [0.3, 0.5, 1.0, 1.5, 2.0]:
    fps = find_fixed_points_variant4(r)
    print(f"   r = {r:.1f}: {[f'{fp:.4f}' for fp in fps]}")

print("\n4. ДИАПАЗОН МОНОТОННОЙ СХОДИМОСТИ К НУЛЮ (N=4):")
print("   g'(0) = 2r")
print("   Для сходимости: |g'(0)| < 1")
print("   ⟹ r < 0.5")

def plot_trajectory(r_values, x0=0.1, n_iterations=50, variant_N=None, title_suffix=""):
    """График траектории x_n от n"""
    fig, axes = plt.subplots(1, len(r_values), figsize=(5*len(r_values), 4))
    if len(r_values) == 1:
        axes = [axes]

    for idx, r in enumerate(r_values):
        if variant_N is None:
            trajectory = iterate_map(logistic_map, x0, r, n_iterations)
            title = f'r={r:.2f}'
        else:
            trajectory = iterate_map(g_variant, x0, r, n_iterations, variant_N)
            title = f'r={r:.2f}'

        axes[idx].plot(trajectory, 'o-', markersize=5, linewidth=1.5)
        axes[idx].set_xlabel('n', fontsize=12)
        axes[idx].set_ylabel('$x_n$', fontsize=12)
        axes[idx].set_title(title, fontsize=13, fontweight='bold')
        axes[idx].grid(True, alpha=0.3)

    plt.suptitle(title_suffix, fontsize=15, fontweight='bold')
    plt.tight_layout()
    plt.show()

print("\n   Графики сходимости для N=4:")
plot_trajectory([0.3, 0.5, 1.0, 1.5], x0=0.1, n_iterations=40,
                variant_N=VARIANT_N, title_suffix=f"Вариант N={VARIANT_N}, x₀=0.1")

# HARD LEVEL

print("\n" + "="*70)
print("HARD LEVEL")
print("="*70)

print("\n1. ИЗМЕНЕНИЕ ДЛИНЫ ЦИКЛА при r ∈ (3, r∞):")
print("   Происходит каскад удвоения периода:")
print("   m = 1 → 2 → 4 → 8 → 16 → 32 → ...")
print("   Ограничение: m = 2ᵏ (степени двойки)")

def lamereу_stairs(f, x0, r, n_steps, variant_N=None):
    """Построение лестницы Ламерея"""
    trajectory = iterate_map(f, x0, r, n_steps, variant_N)

    plt.figure(figsize=(10, 8))

    x = np.linspace(0, max(1, max(trajectory)*1.1), 1000)
    if variant_N is None:
        y = logistic_map(x, r)
        title = f'Лестница Ламерея: Логистическое, r={r:.3f}, x₀={x0}'
    else:
        y = g_variant(x, r, variant_N)
        title = f'Лестница Ламерея: N={variant_N}, r={r:.3f}, x₀={x0}'

    plt.plot(x, y, 'b-', linewidth=2.5, label='Отображение', zorder=1)
    plt.plot(x, x, 'k--', linewidth=1.5, label='y=x', zorder=1)

    for i in range(len(trajectory) - 1):
        plt.plot([trajectory[i], trajectory[i]], 
                [trajectory[i], trajectory[i+1]], 
                'r-', linewidth=1.2, alpha=0.7, zorder=2)
        plt.plot([trajectory[i], trajectory[i+1]], 
                [trajectory[i+1], trajectory[i+1]], 
                'r-', linewidth=1.2, alpha=0.7, zorder=2)

    plt.plot(trajectory[0], 0, 'go', markersize=12, label=f'Начало', zorder=3)
    plt.plot(trajectory[-1], trajectory[-1], 'ro', markersize=10, 
             label=f'После {n_steps} итераций', zorder=3)

    plt.xlabel('$x_n$', fontsize=13)
    plt.ylabel('$x_{n+1}$', fontsize=13)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xlim(0, max(1, max(trajectory)*1.05))
    plt.ylim(0, max(1, max(trajectory)*1.05))
    plt.tight_layout()
    plt.show()

print("\n2. ЛЕСТНИЦА ЛАМЕРЕЯ:")
print("\n   Цикл периода 1 (r=2.8):")
lamereу_stairs(logistic_map, 0.1, 2.8, 25)

print("\n   Цикл периода 2 (r=3.2):")
lamereу_stairs(logistic_map, 0.1, 3.2, 30)

print("\n   Цикл периода 4 (r=3.5):")
lamereу_stairs(logistic_map, 0.1, 3.5, 40)

print("\n   Интерпретация:")
print("   - Период 1: спираль стягивается к неподвижной точке")
print("   - Период 2: прямоугольник между двумя точками")
print("   - Период 4: прямоугольник между четырьмя точками")

print(f"\n3. ЛЕСТНИЦА ЛАМЕРЕЯ ДЛЯ ВАРИАНТА N={VARIANT_N}:")
lamereу_stairs(g_variant, 0.1, 1.0, 30, variant_N=VARIANT_N)
lamereу_stairs(g_variant, 0.1, 1.8, 40, variant_N=VARIANT_N)

def analyze_cycle_length(f, r_values, x0=0.5, n_transient=500, n_sample=100, variant_N=None):
    """Анализ длины цикла для разных r"""
    cycle_lengths = []

    for r in r_values:
        trajectory = iterate_map(f, x0, r, n_transient + n_sample, variant_N)
        steady_state = trajectory[n_transient:]
        unique_values = len(np.unique(np.round(steady_state, 6)))
        cycle_lengths.append(min(unique_values, n_sample))

    plt.figure(figsize=(14, 6))
    plt.plot(r_values, cycle_lengths, '-', linewidth=2, color='darkblue')
    plt.xlabel('r', fontsize=13)
    plt.ylabel('Длина цикла', fontsize=13)

    if variant_N is None:
        plt.title('Зависимость длины цикла от r (Логистическое)', fontsize=15, fontweight='bold')
    else:
        plt.title(f'Зависимость длины цикла от r (Вариант N={variant_N})', fontsize=15, fontweight='bold')

    plt.grid(True, alpha=0.3)
    plt.yscale('log')
    plt.tight_layout()
    plt.show()

print("\n4. АНАЛИЗ ДЛИНЫ ЦИКЛОВ:")

print("\n   Для логистического отображения:")
r_range_log = np.linspace(2.8, 3.6, 500)
analyze_cycle_length(logistic_map, r_range_log, x0=0.1)

print(f"\n   Для варианта N={VARIANT_N}:")
r_range_var = np.linspace(0.5, R_MAX, 500)
analyze_cycle_length(g_variant, r_range_var, x0=0.1, variant_N=VARIANT_N)

print("\n" + "="*70)
print("РАБОТА ЗАВЕРШЕНА")
print("Все графики построены для Easy, Normal и Hard уровней")
print("="*70)