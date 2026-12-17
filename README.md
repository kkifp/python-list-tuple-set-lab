# Python 列表、元组、集合实验

## 实验信息
- 课程：Python程序设计
- 实验名称：Python列表、元组、集合实验实训
- 实验类型：验证 + 综合设计 + 分析探究
- 实验学时：2学时
- 环境：Python 3.x，PyCharm / VSCode

运行方式
在项目根目录执行：

bash
python src/task1_slice_delete.py
python src/task2_hash_test.py
python src/task3_set_ops.py
python src/task4_dedup.py
python src/task5_course_selection.py
也可以直接在 PyCharm 中右键对应文件运行。

实验内容摘要
任务1：探究 del ls[切片] 的索引计算规则，解释循环遍历删除导致漏删的 bug；

任务2：测试嵌套容器可哈希性，说明 list、set 不可哈希，frozenset 可哈希；

任务3：实现集合交集、并集、差集、对称差及集合推导式；

任务4：对比 list(set()) 无序去重与保序去重方案；

任务5：完成学生选课编号综合统计，并拓展嵌套列表去重。

## 仓库结构
```text
python-list-tuple-set-lab/
├── README.md
├── .gitignore
├── src/
│   ├── task1_slice_delete.py        # 切片删除探究
│   ├── task2_hash_test.py           # 可哈希测试
│   ├── task3_set_ops.py             # 集合运算与集合推导式
│   ├── task4_dedup.py               # 去重算法对比
│   └── task5_course_selection.py    # 综合设计：选课统计 + 嵌套去重
├── report/
│   └── 实验报告.md
├── screenshots/
│   ├── task1_run.png
│   ├── task2_run.png
│   ├── task3_run.png
│   ├── task4_run.png
│   └── task5_run.png
└── docs/