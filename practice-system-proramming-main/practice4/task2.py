with open("data.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file if line.strip()]

print(f"Количество строк в файле: {len(lines)}")

row_num = int(input("Введите номер строки:\n"))

if 1 <= row_num <= len(lines):
    target_line = lines[row_num - 1]
    
    _, numbers_part = target_line.split(maxsplit=1)
    
    nums = sorted([float(x.strip()) for x in numbers_part.split(",")])
    
    n = len(nums)
    mid = n // 2
    if n % 2 == 1:
        median = nums[mid]
    else:
        median = (nums[mid - 1] + nums[mid]) / 2
        
    print(f"медианное значение в этой строке: {median}")
else:
    print("Строки с таким номером нет в файле.")
