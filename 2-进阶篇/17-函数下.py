# 迭代器
# for 变量 in 可迭代:
# 获取迭代器的两种方法：1.iter() 2.__iter__
# str,list,tuple,dict,set,open()

it = iter("nihao")
print(next(it))
print(next(it))

it = "nihao".__iter__()
print(it.__next__())
print(it.__next__())

its = "haha".__iter__()
while 1:
    try:
        data = its.__next__()
        print(data)
    except StopIteration:
        break


# 生成器：生成器的本质是迭代器
def func():
    print(12345)
    yield 999 # 可以作为return返回，让函数分段执行，通过__next__继续执行
    print(22345)
    yield 888

ret = func()
print(ret) # <generator object func at 0x0000026357612C70>
print(ret.__next__()) # 12345 999
print(ret.__next__()) # 22345 888


def order():
    lst = []
    for i in range(1000):
        lst.append(f"衣服{i}")
        if len(lst) == 50:
            yield lst
            lst = []

gen = order()
print(gen.__next__())
print(gen.__next__())

# 推导式
# 列表推导式：[数据 for循环 if判断]
lst =[i for i in range(10)]
print(lst) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

lst=[i for i in range(1,10,2)]
print(lst) # [1, 3, 5, 7, 9]

lst =[f"衣服{i}" for i in range(10)]
print(lst) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 集合推导式
s = {i for i in range(1,10,2)}
print(s)# {1, 3, 5, 7, 9}

# 字典推导式
lst = ["a","b","c","d"]
dic = {i:lst[i] for i in range(len(lst))}
print(dic) # {0: 'a', 1: 'b', 2: 'c', 3: 'd'}

# 生成器表达式,一次性
gen = (i**2 for i in range(10))
print(gen) # <generator object <genexpr> at 0x000002438648FAE0>
print(gen.__next__()) # 0
print(gen.__next__()) # 1
print(gen.__next__()) # 4
s = list(gen)
print(s) # [9, 16, 25, 36, 49, 64, 81]



# 匿名函数，lambda表达式
# 变量 = lambda 参数1,参数2,参数3...:返回值
fn = lambda a,b : a+b
print(fn) # <function <lambda> at 0x000002588865F2E0>
ret = fn(1,2)
print(ret) # 3

