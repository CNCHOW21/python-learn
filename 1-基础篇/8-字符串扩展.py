name='你好'
name1="你好"
name2="""你好"""
print(name) # 你好
print(name1)# 你好
print(name2)# 你好

name3='"nihao"'
print(name3) # "nihao"

name4="'nihaoaaa'"
print(name4) # 'nihaoaaa'

# name5="""liuzhou"" # 报错
name5="\"liuzhou\"" # "liuzhou"
print(name5)

# name6=''liuhzou'' # 报错
name6='\'liuhzou\''
print(name6)

# ==================字符串拼接

print("和我学" + "python")

usrname="liuzhou"
address="武汉市"
age=23
print("我叫"+usrname+",地址是"+address)
# TypeError: can only concatenate str (not "int") to str
# print("我叫"+usrname+",地址是"+address+",年龄是"+ age)

# ==================字符串格式化

# %s占位符，将内容转换成字符串，放入占位位置
# %d占位符，将内容转换成整型，放入占位位置
# %f占位符，将内容转换成浮点数，放入占位位置
message="我叫%s,地址是%s,年龄是%s"%(usrname,address,age)
print(message) # 我叫liuzhou,地址是武汉市,年龄是23

price =108.5
message="我叫%s,年龄是%d,月薪%f"%(usrname,age,price)
print(message) # 我叫liuzhou,年龄是23,月薪108.500000