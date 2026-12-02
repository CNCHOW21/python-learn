name =input("你好，请输入你的姓名：")
age =input("你好，请输入你的年龄：")
price =108.5

# 占位符
message="我叫%s,年龄是%d,月薪%f"%(name,int(age),price)
print(message)

format_message = "我叫{},年龄是{},月薪{}".format(name,age,price)
print(format_message)

format_message = f"我叫{name},年龄是{age},月薪{price}"
print(format_message)

# 根据索引取字符串
s = "我叫刘宪华"
print(s[1]) # 叫
print(s[-1]) # 倒数第一 华

# 字符串切片，截取某一段字符串
print(s[0:2]) # 我叫 取0,1 不包含2
print(s[:2]) # 从头截取

print(s[2:]) # 刘宪华，从第三个开始截取

print(s[:])   # 从开头开始截取

m = "我爱你"
print(m[::-1]) # -表示从右往左

sm = "abcdefghijklmnopqrst"
print(sm[2:5:2]) # 从第3个开始取3个字符cde，然后没2个step取元素ce
print(sm[3:8:2]) # 从第3个开始取5个字符defgh，然后没2个step取元素dfh


# 字符串的常规操作
# 首字母大写
a  = "python"
a1 = a.capitalize() # 首字母大写
print(a1) # Python

b = "python is good"
b1 = b.title() # 每个单词首字母大写
print(b1) # Python Is Good

# 大小写
c = "python is bad"
c1 = c.lower() # 小写
c2 = c.upper() # 大写
print(c1) # python is bad
print(c2) # PYTHON IS BAD

# 去空格
d  = " java is good "
print(d.strip()) #  首尾去空格 java is good

# 替换
e = "python is good"
e1 = e.replace(" ", "") # 替换所有的空格
print(e1) # pythonisgood

# 切割
f = "python_is_good"
f1 = f.split("_") # 切割
print(f1)

# 判断字符串是否存在
g = "python is good"
g1 = g.find("on") # 4 不在返回-1
g2 = g.index("on") # 4 不在就会报错
print(g1)
print(g2)
print("good" in g) # True
print("good" not in g) # True

# 字符串以什么开头
g3 =g.startswith("p") # 以什么开头
print(g3) # True

# 字符串以什么结尾
g4 =g.endswith("d") # 以什么结尾
print(g4)  # True

# 判断是否为整数
g5 = g.isdigit() # 判断是否为整数
g6 = "120122".isdigit() # 判断是否为整数
print(g5)  # False
print(g6)  # True

#将数组的字符串连接
h = ["wo","xi","huan","ni"]
h1 = "|".join(h) # 将数组里面的字符串连接起来
print(h1) # wo|xi|huan|ni

