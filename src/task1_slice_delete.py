# 任务1：切片删除深度探究
print("===== 任务1 切片删除探究 =====")

# 1. 正步长切片删除
ls1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
del ls1[::3]
print("ls1 删除[::3]后:", ls1)

# 2. 带起始位置的正步长切片删除
ls2 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
del ls2[1::3]
print("ls2 删除[1::3]后:", ls2)

# 3. 负步长切片删除
ls3 = [0, 1, 2, 3, 4, 5]
del ls3[::-2]
print("ls3 删除[::-2]后:", ls3)

# 4. 遍历中删除偶数：观察是否漏删
ls4 = [1, 2, 3, 4, 5, 6]
for i in ls4:
    if i % 2 == 0:
        ls4.remove(i)
print("ls4 循环删除偶数结果:", ls4)

# 5. 反例：更明显展示遍历删除导致漏删
ls_bug = [1, 2, 3, 4, 5, 6]
for i in ls_bug:
    if i < 5:
        ls_bug.remove(i)
print("ls_bug 删除小于5的元素:", ls_bug)

# 6. 安全方案：列表推导新建列表
ls_safe = [1, 2, 3, 4, 5, 6]
ls_safe = [x for x in ls_safe if x % 2 != 0]
print("安全删除偶数结果:", ls_safe)