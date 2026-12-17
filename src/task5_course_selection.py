# task5_course_selection.py
# 任务5：综合设计题——学生选课编号统计 + 嵌套列表去重拓展

print("===== 任务5 综合选课统计 =====")

class1 = [101, 103, 105, 107, 109, 103, 101]
class2 = [102, 104, 106, 108, 109, 107, 102]

print("1班原始选课列表:", class1)
print("2班原始选课列表:", class2)


def unique_keep_order(seq):
    """保留第一次出现顺序去重"""
    seen = set()
    result = []
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


# ① 分别获取两个班不重复的选课学生编号（保序）
u1 = unique_keep_order(class1)
u2 = unique_keep_order(class2)
print("\n① 两个班不重复选课编号（保留首次出现顺序）：")
print("1班不重复编号:", u1)
print("2班不重复编号:", u2)

# 转为集合，便于进行集合运算
s1 = set(u1)
s2 = set(u2)

# ② 同时选两门课的学生编号（交集）
both = s1 & s2
print("\n② 同时选两门课的学生编号（交集 s1 & s2）：")
print("结果:", both)

# ③ 只选其中一门课的学生编号（对称差）
only_one = s1 ^ s2
print("\n③ 只选其中一门课的学生编号（对称差 s1 ^ s2）：")
print("结果:", only_one)
print("说明：对称差 = (1班有2班无) ∪ (2班有1班无)")

# ④ 选了1班但是没有选2班的学生编号（差集）
only_c1 = s1 - s2
print("\n④ 选了1班但没有选2班的学生编号（差集 s1 - s2）：")
print("结果:", only_c1)

# ⑤ 将交集结果转为元组，并验证可存入集合
t_both = tuple(sorted(both))
print("\n⑤ 交集结果转元组：")
print("交集集合:", both)
print("排序后转元组:", t_both)
print("为什么可以转元组并放入集合？")
print("原因：交集中的元素都是 int，可哈希；转成元组后，元组内部仍是可哈希 int，因此整个元组可哈希，可以放入集合。")
print("验证元组可放入集合:", {t_both})


# ===== 拓展：嵌套列表去重 =====
print("\n===== 拓展：嵌套列表去重 =====")
nest = [[1, 2], [3, 4], [1, 2], [5, 6]]
print("原始嵌套列表 nest:", nest)

seen_nest = set()
result_nest = []

for item in nest:
    key = tuple(item)  # 内层 list 不可哈希，先转成 tuple
    if key not in seen_nest:
        seen_nest.add(key)
        result_nest.append(list(key))  # 按需转回 list

print("去重后嵌套列表:", result_nest)
print("说明：先转 tuple 解决不可哈希问题，去重后再转回 list。")