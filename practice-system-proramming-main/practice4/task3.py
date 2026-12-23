def is_valid_utf8(numbers):
    remaining_bytes = 0

    for num in numbers:
        if not (0 <= num <= 255):
            return False

        binary = f"{num:08b}"

        if remaining_bytes == 0:
            if binary.startswith("0"):
                remaining_bytes = 0
            elif binary.startswith("110"):
                remaining_bytes = 1
            elif binary.startswith("1110"):
                remaining_bytes = 2
            elif binary.startswith("11110"):
                remaining_bytes = 3
            else:
                return False
        else:
            if not binary.startswith("10"):
                return False
            remaining_bytes -= 1

    return remaining_bytes == 0


with open("codeUTF-8.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        nums = list(map(int, line.split()))
        print(is_valid_utf8(nums))
