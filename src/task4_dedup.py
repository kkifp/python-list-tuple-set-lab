# task4_dedup.py
# 任务4：去重算法对比（保序 vs 无序去重）

print("===== 任务4 去重算法对比 =====")

data = [5, 2, 7, 2, 5, 9, 7, 3, 9, 1]
print("原始列表 data:", data)

# 方案1：利用 set 去重（简洁，但丢失原顺序）
res1 = list(set(data))
print("方案1 list(set(data)) 去重结果:", res1)

# 方案2：手写保序去重（保留第一次出现顺序）
res2 = []
for num in data:
    if num not in res2:
        res2.append(num)
print("方案2 手写保序去重结果:", res2)

# 拓展：利用字典 key 唯一且保持插入顺序，一行实现保序去重
res3 = list(dict.fromkeys(data))
print("拓展 dict.fromkeys(data) 保序去重结果:", res3)

# 对比验证：两种保序方案结果一致
print("方案2与拓展结果是否一致:", res2 == res3)