# 作用域，变量的访问权限
a = 10 #全局变量

def order(*param):
    b=20 #局部变量

# 函数嵌套
def func1():
    def func2(): #局部函数
        print("func2")
    return func2

print(func1()) # <function func1.<locals>.func2 at 0x0000021F9FE0F2E0> local表示局部
ret = func1()
# print(ret())


# global在局部引入全局的变量
def func3():
    global a
    a = 20
    return a
print(func3())

# 闭包，在函数内部
# nonlocal向外找一层局部变量
def func4():
    w = 100
    def func5():
        nonlocal w
        w = 200
    func5()
    print(w)

func4()






