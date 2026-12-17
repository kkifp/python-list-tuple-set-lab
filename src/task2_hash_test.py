# task2_hash_test.py
# 任务2：嵌套容器与可哈希深度辨析
# 说明：用 try-except 依次测试每个对象能否加入集合，记录成功或报错

print("===== 任务2 可哈希测试 =====")

s = set()

tests = [
    ((1, 2, 3), "全 int 元组 (1,2,3)"),
    ((1, [2, 3]), "含 list 的元组 (1,[2,3])"),
    ([1, 2], "列表 [1,2]"),
    (frozenset({1, 2}), "frozenset({1,2})"),
    ({1, 2}, "集合 {1,2}"),
]

for obj, name in tests:
    try:
        s.add(obj)
        print(f"成功加入: {name}")
    except TypeError as e:
        print(f"报错: {name} -> {type(e).__name__}: {e}")

print("最终集合 s:", s)

# 拓展：集合里放集合的正确方式
print("\n===== 拓展：集合嵌套集合 =====")
outer = set()
inner1 = frozenset({1, 2})
inner2 = frozenset({3, 4})
outer.add(inner1)
outer.add(inner2)
print("用 frozenset 嵌套后的集合:", outer)