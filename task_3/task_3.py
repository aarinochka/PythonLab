import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad

hours = np.array([0, 1, 4, 6, 11, 13, 16, 20, 22])
temps = np.array([18.5, 16.6, 18.2, 21.5, 24.8, 27.1, 23.6, 20.0, 17.3])

f_interp = interp1d(hours, temps, kind="cubic", fill_value="extrapolate")
hourly = np.arange(0, 24)
temp_hourly = f_interp(hourly)

res_min = minimize_scalar(
    lambda x: float(f_interp(x)), bounds=(0, 23), method="bounded"
)
res_max = minimize_scalar(
    lambda x: -float(f_interp(x)), bounds=(0, 23), method="bounded"
)

min_temp = res_min.fun
min_hour = res_min.x
max_temp = -res_max.fun
max_hour = res_max.x

avg_temp, _ = quad(lambda x: float(f_interp(x)), 0, 23)
avg_temp /= 23


def f_norm(x):
    return float(f_interp(x)) - 22.0

roots = []
for h in range(0, 23):
    a, b = h, h + 1
    fa, fb = f_norm(a), f_norm(b)
    if fa == 0:
        roots.append(a)
    elif fa * fb < 0:
        roots.append(root_scalar(f_norm, bracket=[a, b], method='brentq').root)

root1, root2 = roots[0], roots[1]


def format_time(t):
    h = int(t)
    m = int(round((t - h) * 60))
    if m == 60:
        h += 1
        m = 0
    return f"{h} ч {m} мин"


plt.figure(figsize=(10, 5))
plt.scatter(hours, temps, color="red", label="Исходные данные (с пропусками)")
plt.plot(hourly, temp_hourly, color="blue", label="Восстановленная температура")
plt.axhline(22, color="green", linestyle="--", label="Норма 22°C")
plt.scatter([min_hour, max_hour], [min_temp, max_temp], color="black", zorder=5)
plt.annotate(
    f"Min: {min_temp:.1f}°C в {format_time(min_hour)}",
    (min_hour, min_temp),
    textcoords="offset points",
    xytext=(0, -15),
)
plt.annotate(
    f"Max: {max_temp:.1f}°C в {format_time(max_hour)}",
    (max_hour, max_temp),
    textcoords="offset points",
    xytext=(0, 10),
)
plt.title("Температура за сутки")
plt.xlabel("Час")
plt.ylabel("Температура, °C")
plt.legend()
plt.grid(True)
plt.savefig(r'C:\Users\gak72\Рабочий стол\uni\python\lab3\task_3\plot.png', dpi=150, bbox_inches='tight')
print(f"Минимум: {min_temp:.2f}°C в {format_time(min_hour)}")
print(f"Максимум: {max_temp:.2f}°C в {format_time(max_hour)}")
print(f"Средняя температура за день: {avg_temp:.2f}°C")
print(f"Пересечение нормы 22°C: в {format_time(root1)} и в {format_time(root2)}")