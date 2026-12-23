def f(tree):
    if not tree:
        return True

    def is_mirror(left_idx, right_idx):
        left_val = tree[left_idx] if left_idx < len(tree) else None
        right_val = tree[right_idx] if right_idx < len(tree) else None

        if left_val is None and right_val is None:
            return True
        if left_val is None or right_val is None or left_val != right_val:
            return False

        outer = is_mirror(2 * left_idx + 1, 2 * right_idx + 2)
        inner = is_mirror(2 * left_idx + 2, 2 * right_idx + 1)
        return outer and inner

    return is_mirror(1, 2)


print(f([1, 2, 2, 3, 4, 4, 3]))
print(f([1, 2, 2, None, 3, None, 3]))
