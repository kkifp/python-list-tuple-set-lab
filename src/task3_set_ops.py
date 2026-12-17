# task3_set_ops.py
# 任务3：集合全部运算 + 集合推导式

print("===== 任务3 集合运算与集合推导式 =====")

A = {2, 4, 6, 8, 10, 12}
B = {3, 6, 9, 12, 15}

print("集合 A:", A)
print("集合 B:", B)

# 1. 交集：同时属于 A 和 B 的元素
inter = A & B
print("交集 A & B:", inter)

# 2. 并集：属于 A 或 B 的所有元素
union = A | B
print("并集 A | B:", union)

# 3. 差集：A - B，属于 A 但不属于 B
diff_ab = A - B
print("差集 A - B:", diff_ab)

# 4. 差集：B - A，属于 B 但不属于 A
diff_ba = B - A
print("差集 B - A:", diff_ba)

# 5. 对称差集：只属于其中一个集合的元素（不同时属于两个）
sym_diff = A ^ B
print("对称差集 A ^ B:", sym_diff)

# 6. 集合推导式：1~30 中所有能被 4 整除的数字
div_by_4 = {x for x in range(1, 31) if x % 4 == 0}
print("1~30 中能被 4 整除的集合:", div_by_4)