# 函数的定义：对特定的功能或者代码块进行封装，需要时直接调用
# def 函数名字():
# 函数名称()

def order():
    print("你好啊！")
order()


def order(name:str):
    print(name)
order("hahahahah")


def order1(name):
    print(name)
order1("hahahahah31312")


def order2(name, size, volume):
    print(name, size, volume)
order2("笔记本","14寸","3kg")
order2(size="14寸",volume="3kg",name="笔记本") # 关键字参数


def order3(*param): #动态参数，*接受的值统一放在元祖里面('笔记本1', '15寸', '2kg')
    print(param)
order3("笔记本1","15寸","2kg")


def order4(**param):
    print(param)
order4(a=1,b=2,c=3) # 关键字参数，  数组{'a': 1, 'b': 2, 'c': 3}


def order5(a, b, c="哈哈", *args, **param):
    print(a, b, c, *args, param)
order5(1,2,3,4,5,6,7,8,aaa="11",bb="22",cc="33") # 1 2 3 4 5 6 7 8 {'aaa': '11', 'bb': '22', 'cc': '33'}


def order6(*param):
    print(param)

lst = [1,2,3,4,5]
order6(*lst) # (1, 2, 3, 4, 5)

def order7(*param):
    print(param)
    return param

def order8(*param):# 函数默认返回None
    pass
print(order8())

def order9(*param):
    return 1,2,3,4,5
print(order9()) # 多个值返回元祖
