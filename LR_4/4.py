temps = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

max_temp = max(temps)
min_temp = min(temps)
avg_temp = round(sum(temps) / len(temps), 1)
days_above_avg = len([t for t in temps if t > avg_temp])
sorted_temps = sorted(temps)
fahrenheit_temps = [round(c * 9 / 5 + 32, 1) for c in temps]

print(f"Температуры: {temps}")
print(f"Максимальная: {max_temp}°C")
print(f"Минимальная: {min_temp}°C")
print(f"Средняя: {avg_temp}°C")
print(f"Дней выше средней: {days_above_avg}")
print(f"Отсортированные температуры: {sorted_temps}")
print(f"Температуры в Фаренгейтах: {fahrenheit_temps}")
