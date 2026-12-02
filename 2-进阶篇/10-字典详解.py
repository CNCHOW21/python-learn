# 字典是以键值对形式存储数据
dic = {"a":"1","b":"2","c":"3","d":"4","e":"5"}
value = dic["c"]
print(value)

# 字典的key必须是可哈希的数据类型，不可变
# 字典的value可以是任何类型
dic ={"a":["1","2","3"],"b":"4","c":"5"}
print(dic)

dic[1] = "bbbbbb" # 在后面追加
print(dic)

dic["b"] = "122" # 修改
print(dic)

dic.setdefault("ddddd","222") # 没有对应的key就设置，否则设置无效
print(dic)

dic.pop("ddddd") # 删除
print(dic)

# print(dic["23333"]) # 如果key不存在，程序会报错
print(dic.get("dddddd")) # 如果key不存在，返回None

a = None
print(type(a)) #
if a is None:
    print("get取不到值！")

for key in dic: # 取出dic的值
    print(key)
    print(dic[key])

print(dic.keys())
print(list(dic.values()))

for item in dic.items():
    # print(item)
    # print(item[0]) # key
    # print(item[1]) # value
    key,value = item # 等价于a,b=(1,2)，item为元祖
    print(key,value)

print("="*10)
for key,value in dic.items():
    print(key,value)

