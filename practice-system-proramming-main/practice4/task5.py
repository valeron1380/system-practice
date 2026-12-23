# 5.1
def f1(tree1, tree2):
    if len(tree1) != len(tree2):
        return False
    for i in range(len(tree1)):
        if tree1[i] != tree2[i]:
            return False
    return True

print(f1([1, 2, 3], [1, 2, 3]))
print(f1([1, 2, None], [1, None, 2]))
print(f1([3, 2, 3], [3, 3, 2]))



# 5.2 
def f2(tree1, tree2):
    max_len = max(len(tree1), len(tree2))
    is_same = True

    for i in range(max_len):
        val1 = tree1[i] if i < len(tree1) else None
        val2 = tree2[i] if i < len(tree2) else None

        if val1 != val2:
            if is_same:
                print(False)
                is_same = False
            print(f"Несовпадение в узле {i}: дерево 1 -> {val1}, дерево 2 -> {val2}")

    return is_same

print("Результат 1:", f2([1, 2, 3], [1, 2, 3]))
print()
print("Результат 2:", f2([1, 2, None], [1, None, 2]))
print()
print("Результат 3:", f2([3, 2, 3], [3, 3, 2]))
