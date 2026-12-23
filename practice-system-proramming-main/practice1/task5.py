def formate_date(date_str):
    months =  [ "jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]

    parts = date_str.split("-")

    month_num = int(parts[1])
    day_num = int(parts[2])

    month_name = months[month_num - 1]

    return (f"{day_num} {month_name}")

print(formate_date("2020-01-05"))
print(formate_date("2026-02-01"))