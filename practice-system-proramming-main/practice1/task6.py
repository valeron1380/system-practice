def past_days(date_str):

    days_in_months =  [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    parts = date_str.split("-")

    year_num = int(parts[0])
    month_num = int(parts[1])
    day_num = int(parts[2])

    total_days = sum(days_in_months[:month_num - 1]) + day_num

    if month_num > 2 and ((year_num % 4 == 0 and year_num % 100 != 0) or (year_num % 400 == 0)): # проверка на високостный год
        total_days += 1

    return total_days


print(past_days("2020-01-05"))
print(past_days("2026-02-01"))