def count_moves(disk_index, positions, start_rod, target_rod, helper_rod):
    if disk_index < 0:
        return 0

    current_rod = positions[disk_index]

    if current_rod == start_rod:
        return count_moves(disk_index - 1, positions, start_rod, helper_rod, target_rod)

    if current_rod == target_rod:
        half_moves = 2 ** disk_index
        rest_moves = count_moves(disk_index - 1, positions, helper_rod, target_rod, start_rod)
        if rest_moves == -1:
            return -1
        return half_moves + rest_moves

    return -1


n = int(input())
positions = [int(input()) for _ in range(n)]

result = count_moves(n - 1, positions, 1, 2, 3)
print(result)
