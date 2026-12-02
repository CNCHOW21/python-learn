# init方法每次在创建新对象时，会调用一次
class A1:
    count = 0 # 类属性
    def __init__(self):
        self.count = 1 # 对象属性
        print("初始化方法")
    def test(self):
        print("调用test方法")
a = A1()
a.test()
a1 = A1()

print(a.count) # 通过对象调用，无法分清是对象属性还是类属性，默认调用对象属性，没有就找类属性
print(A1.count) # 调用类属性，建议使用这种写法


class A2:
    count = 0 # 类属性
    def __init__(self):
        self.count = 1 # 对象属性
        print("初始化方法")
    def test(self):
        print("调用test方法")
a = A2()
a.test()
a2 = A2()

print(a.count) # 通过对象调用，无法分清是对象属性还是类属性，默认调用对象属性，没有就找类属性
a.count = 99
print(a.count) # 对象属性的值已经修改成99,实际上是在a对象中新建了count属性
print(A2.count) # 类属性的值还是0,没有变成99

# 类方法
class A3:
    count = 0
    def __init__(self, name):
        self.name = name
        A3.count += 1
    # 类方法
    @classmethod
    def count1(cls):
        print(f'类方法工具对象的数量：{cls.count}')
    # 实例方法
    def count2(self):
        print(f'实例方法工具对象的数量：{self.count}')

A3.count1() # 类方法可以通过类直接调用，相当于java的静态方法
# A3.count2() # 实例方法不能通过类直接调用

a = A3("haha")
a.count1()

# 静态方法
class A4:
    @staticmethod
    def count1():
        print("haha")

A4.count1()
print("==="*50)

# 单例模式
class A5:
    def __new__(cls, *args, **kwargs):
        print("创建对象，分配空间")
        # 为对象分配空间按，父类中的new方法是一个类方法
        instance = super().__new__(cls)
        return instance
    def __init__(self):
        print("haha")
# 创建对象，分配空间
# haha
# 先执行new方法，再执行init方法
a = A5()
print(a)

print("==="*50)
class A6:
    instance = None
    def __new__(cls, *args, **kwargs):
        if cls.instance is None:
            # 为对象分配空间按，父类中的new方法是一个类方法
            cls.instance = super().__new__(cls)
        return cls.instance
    def __init__(self):
        print("haha")
# 创建对象，分配空间
# haha
# 先执行new方法，再执行init方法
a = A6()
a1 = A6()
print(a)
print(a1)


print("==="*50)
# init方法只执行一次
class A7:
    instance = None
    init_flag = False
    def __new__(cls, *args, **kwargs):
        if cls.instance is None:
            # 为对象分配空间按，父类中的new方法是一个类方法
            cls.instance = super().__new__(cls)
        return cls.instance
    def __init__(self):
        if self.init_flag:
            return
        self.init_flag = True
        print("haha")
# 创建对象，分配空间
# haha
# 先执行new方法，再执行init方法
a = A7()
a1 = A7()
print(a)
print(a1)