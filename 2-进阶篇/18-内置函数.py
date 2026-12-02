# 内置函数，比如print
import sys

print("ahahhaa")

s = "123"
bool(s)
int(s)
float(s)

# bin,oct,hex
a = 18
print(bin(a))  # 二进制0b10010
print(oct(a))  # 八进制0o22
print(hex(a))  # 十六进制0x12

print(int(0b10010))

# sum,min,max,pow
a = 10
b = 3
print(pow(a, b))  # 10的三次方 ， 1000
print(a ** b)  # 同上

lst = [12, 14, 37, 11, 15]
print(max(lst))
print(min(lst))
print(sum(lst))

s = {1, 2, 3, 4, 5}
lst = list(s)  # list内部有循环
print(lst)  # [1, 2, 3, 4, 5]

# slice
s = slice(1, 4, 2)  # [1:4:2]
print("尼奥很票鞍山市"[s])

# format,ord,chr

a = 18
print(format(a, "b"))  # 二进制
print(format(a, "08b"))  # 八个数字组成的二进制，不足的补0
print(format(a, "o"))  # 八进制
print(format(a, "x"))  # 十六进制

print(ord("你"))  # unicode的码位20320

print(chr(20320))  # 根据编码位置找到汉字 你

# enumerate, all , any
print(all([0, "123", "dd"]))  # all相当于and   false and true and true
print(any([0, "123", "dd"]))  # any相当于or     false or true or true

lst = ["赵露思", "张馨予", "章若楠", "孙千", "刘浩存", "林允", "王楚然", "孟子义"]

for item in enumerate(lst):
    print(item)
    print(item[1])

for index, item in enumerate(lst):
    print(index, item)

# hash值
print(hash("林允"))  # 1353832226300701159 每次运行完后，都会变化

s = "呵呵呵"
print(help(s))  # 帮助
print(dir(s))  # 可执行的操作

# zip 把多个可迭代的合并
lst1 = ["haha","nini","hehe"]
lst2 = ["0","1","2"]
lst3 = [1,2,3]

res = zip(lst1, lst2, lst3)
print(res)
for item in res:
    print(item)

# locals
a =188
print(locals()) # locals写在全局作用域范围内，此时看到的就是全局作用域的内容

def func():
    a = 222
    print(locals()) # locals写在局部作用域范围内，此时看到的就是局部作用域的内容

# globals 只显示全局的内容
def func():
    a = 222
    print(globals())

# sorted 排序
lst =[1,2,6,3,8,5]
s = sorted(lst) # 从小到大排序
s = sorted(lst, reverse=True) # 从大到小排序
print(s)

lst =["sss","wee","说到底","ssdd","ssdfdd"]
def func(item):
    return len(item)
s = sorted(lst,key=func) # 将lst的参数依次传入func方法
s1 = sorted(lst,key=lambda x: len(x)) # 将lst的参数依次传入func方法
print(s)
print(s1)

# filter 筛选
lst = ["石首市","掉的多", "ggg3333"]

f = filter(lambda x:len(x)>3,lst) # 过滤掉长度大于3的元素
f1 = filter(lambda x:not len(x)>3,lst)
print(list(f))
print(list(f1))

f2 =map(lambda x:len(x),lst)
print(list(f2))

# 递归,python默认有递归的上限次数
def func():
    print("hello")
    func()

# func()

print(sys.getrecursionlimit()) # 递归上限


# 
