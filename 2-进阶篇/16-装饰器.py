def func():
    print("hello world")

def func1(fn): # 函数可以当成变量
    fn()

func1(func)

def func2():
    print("hello world22222")

func = func2
print(func())



def guanjia(game):
    def inner():
        print("开始")
        game()
        print("结束")
    return inner

def lol():
    print("英雄联盟")

def dnf():
    print("地下城与勇士")

lol = guanjia(lol)
lol()

dnf = guanjia(dnf)
dnf()

# @guanjia的效果与lol = guanjia(lol)一样，对lol重新封装
@guanjia
def lol():
    print("英雄联盟")

@guanjia
def dnf():
    print("地下城与勇士")

lol()
dnf()

# 装饰器本质上是一个闭包，可以在函数前后添加新功能，但是不改变原来的代码，类似於java的切面
# def wrapper(fn): wrapper：装饰器，fn：目标函数


def guanjia(game):
    def inner(*args, **kwargs):
        print("开始")
        game(*args, **kwargs)
        print("结束")
    return inner

# @guanjia的效果与lol = guanjia(lol)一样，对lol重新封装
@guanjia
def lol(username, password):
    print("英雄联盟", username, password)

@guanjia
def dnf(username, password, role):
    print("地下城与勇士", username, password, role)

lol("liuz","123")
dnf("liuz", "123", "admin")


def guanjia(game):
    def inner(*args, **kwargs):
        print("开始11")
        ret = game(*args, **kwargs)
        print("结束11")
        return ret
    return inner

@guanjia
def lol(username, password):
    print("英雄联盟111", username, password)
    return username

print(lol("liuz", "123"))