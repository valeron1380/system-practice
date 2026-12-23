months_names = {
    1: "Январь", 2: "Февраль", 3: "Март", 4: "Апрель",
    5: "Май", 6: "Июнь", 7: "Июль", 8: "Август",
    9: "Сентябрь", 10: "Октябрь", 11: "Ноябрь", 12: "Декабрь"
}

growth_counts = {month: 0 for month in range(1, 13)}
prev_temp = None

with open("data_weather.txt", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()
        if not parts:
            continue
        
        date_str = parts[1]
        current_temp = float(parts[2])
        
        month = int(date_str.split("-")[1])
        
        if prev_temp is not None and current_temp > prev_temp:
            growth_counts[month] += 1
            
        prev_temp = current_temp

for month_num in range(1, 13):
    print(f"{months_names[month_num]}: {growth_counts[month_num]}")