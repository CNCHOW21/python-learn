# 用[]表示列表，列表中的元素通过，隔开
a = [1,"2",3.14,["aa","bb"]]

lst = ["aaa","bbb","ccc", "ddd", "eee"]

print(lst[0]) # aaa
print(lst[0:2]) # ['aaa', 'bbb']

# 循环取出元素
for item in lst:
    print(item)

# 长度
print(len(lst)) # 5

# 列表的增删改查
lst.append("ggg") # 在最末尾追加
print(lst) # ['aaa', 'bbb', 'ccc', 'ddd', 'eee', 'ggg']

lst.insert(0,"111") # 在index位置新增
print(lst) # ['111', 'aaa', 'bbb', 'ccc', 'ddd', 'eee', 'ggg']

lst.extend(["hhh","iii","jjj"]) # 合并两个列表，批量添加
print(lst) # ['111', 'aaa', 'bbb', 'ccc', 'ddd', 'eee', 'ggg', 'hhh', 'iii', 'jjj']

res = lst.pop(0) # 删除索引的元素，返回被删除的元素
print(lst) # ['aaa', 'bbb', 'ccc', 'ddd', 'eee', 'ggg', 'hhh', 'iii', 'jjj']
print(res) # 111

lst.remove("aaa")
print(lst) # ['bbb', 'ccc', 'ddd', 'eee', 'ggg', 'hhh', 'iii', 'jjj']

lst[2] = "222"
print(lst) # ['bbb', 'ccc', '222', 'eee', 'ggg', 'hhh', 'iii', 'jjj']

# 循环
for i in range(len(lst)):
    if lst[i] == "222":
        print(lst[i])

print("="*50)
# 排序
lst = [111,222,333,777,444,666,555]
lst.sort()
print(lst)
lst.sort(reverse=True)
print(lst)

# 嵌套取值
lst = [111,["111","aaa",["zzz","ccc","ddd"]],333,777,444,666,555]
print(lst[1][2][2])

