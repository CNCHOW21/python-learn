# tuple 元祖，不可变的列表
t = ("111","222","333")

print(t)
print(t[1])
print(t[0:1]) # 返回('111',) 因为('111')会默认字符串
t1 = ("111")
print(t1) # 返回111，变成字符串了

t = ("111","222","333", ["aaa", "bbb", "ccc"]) # 不变的是地址，[]列表里面的内容可以变
t[3][0] = "haha"
print(t) # ('111', '222', '333', ['haha', 'bbb', 'ccc'])


# set集合，无序
s = {"111", "haha", "222","333"} # 只能存放不可变的元素，比如常量，元祖，不能放列表，字典，集合
print(s) # {'111', '333', '222', 'haha'}
s.add("444")
print(s) # {'333', '444', 'haha', '111', '222'}
s.pop() # 弹出最后一个元素
print(s) # {'444', 'haha', '111', '222'}
s.remove("222")
print("="*10)
print(s) # {'444', 'haha', '111'}

for item in s: print(item)


# 创建空
s = set()
t = tuple()
l = list()
s = str()

s1 = {"111","222","333"}
s2 = {"aaa", "bbb", "222"}
print(s1&s2) # 交集 {'222'}
print(s1.intersection(s2)) # 等效上面

print(s1 - s2) # 差集 {'111', '333'}
print(s1.difference(s2)) #