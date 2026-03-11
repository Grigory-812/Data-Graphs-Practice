import pandas as pd                                    #Ввод таблиц
import numpy as np                                     #Ввод нампи для вычисления графика
import matplotlib.pyplot as plt                        #Ввод функции для построения графика

# Загрузка данных
df = pd.read_csv("Data-practice/csv/draft_combine_stats.csv")   #Функция читает таблицу с данными
print(df.columns.tolist())                                      #Вывод колон таблицы

# Первые строки
print("Первые строки")
print(df.head())        #Шапка таблицы (Первые 5 строк)

print("\nИнформация в столбцах")
print(df.info())        #Стуктура таблицы

print("\nБазовая статистика")
print(df.describe())    #Базовая статистика

#Числовой столбец для анализа
data = df["weight"].dropna()                        #Выбор конкретной статистики из таблицы для расчета
col_name = "weight"                                 #Переменная = имя столбца 
print(f"\nСтроим графики по столбцу: {col_name,}")

#Подготовка частот
num_bins = 10                                           #Число интервалов для гистограммы
counts, bin_edges = np.histogram(data, bins=num_bins)   #Частоты, границы интервала 
bin_centers = (bin_edges[:-1]) + bin_edges[1:] / 2      #Считает середину каждого интервала
relative_freq = counts / counts.sum()                   #Относительные частоты
cumulative_freq = np.cumsum(relative_freq)              #Накопительные частоты / накопительная сумма
width = (bin_edges[1] - bin_edges[0]) * 0.85            #Формула подсчета для гистограммы

#Графики
fig, axes = plt.subplots(1, 3, figsize=(16,5))                              #Cоздание окна с графиками и введение переменных (Окно целиком и список из 3 графиков)
fig.suptitle(f"Анализ данных: {col_name}", fontsize=15, fontweight="bold")  #Фронтенд - выведение заголовка и настройка его

#График 1 - Гистограмма частот
axes[0].bar(bin_centers, counts, width=width, color="steelblue", edgecolor="white")     #
axes[0].set_title("Гистограмма частота")
axes[0].set_xlabel(col_name)
axes[0].set_ylabel("Частота")
axes[0].grid(axis="y", alpha=0.4)

#График 2 - Полигон относительных частот
axes[1].plot(bin_centers, relative_freq, marker="o", color="darkorange", linewidth=2)
axes[1].fill_between(bin_centers, counts, relative_freq, alpha=0.15, color="darkorange")
axes[1].set_title("Полигон относительных частот")
axes[1].set_xlabel(col_name)
axes[1].set_ylabel("Относительная частота")
axes[1].grid(alpha=0.4)

#График 3 - кумулята 
axes[2].plot(bin_centers, cumulative_freq, marker="s", color="seagreen", linewidth=2)
axes[2].axhline(y=0.5, color="red", linestyle="--", alpha=0.7, label="50% (Медиана)")
axes[2].set_title("Кумулята")
axes[2].set_xlabel(col_name)
axes[2].set_ylabel("Накопительная частота")
axes[2].set_ylim(0, 1.05)
axes[2].grid(alpha=0.4)
axes[2].legend()

plt.tight_layout()
plt.savefig("Графики.png", dpi=150, bbox_inches="tight")         #Сохранение картинок
plt.show()
        