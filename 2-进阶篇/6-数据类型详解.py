"""
int float bool
str
list
tuple
set
dict
bytes
运算符
文件操作
"""

# 在python中，所有的非0数字都是True，0是False
# 在python中，所有非空字符串都是True，空字符串是False
a = bool(0)
b = bool(2)
print(a) # False
print(b) # True

c = "haha"
d = ""
e = " "
print(bool(c)) # True
print(bool(d)) # False
print(bool(e)) # True

if c:
    print("c不为空判断为true")

if 3:
    print("非零判断为true")
