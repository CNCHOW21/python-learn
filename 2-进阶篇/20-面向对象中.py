
# 继承
class beauty_girl:
    def height(self, height):
        print(f"身高为{height}")
    def shoe_size(self, size):
        print(f"脚码为{size}")
    def married(self, married):
        print(f"是否结婚：{married}")
    def age(self, age):
        print(f"年龄为{age}")

# 继承beauty_girl类
class wangchuran1(beauty_girl):
    def _170cm(self):
        print("身高170cm")

# 继承beauty_girl类,重写父类的方法
class wangchuran2(wangchuran1):
    # 重写父类的方法
    def _170cm(self):
        print("身高172cm")

    def _chunv(self):
        print("周五")

        super()._170cm() # 调用父类的方法
        beauty_girl.age(self,27) # 类调用必须加上self

wang =wangchuran2()

wang._chunv()
wang._170cm()
wang.shoe_size("40码")
wang._chunv()

# 私有属性和私有方法在A类的外部不能直接调用，但是可以通过新增一个公有方法来调用，比如test方法
class A:
    def __init__(self):
        self.num1 = 100
        self.__num2 = 200 # 私有属性

    # 创建私有方法
    def __test(self):
        print(f"执行私有方法{self.num1},{self.__num2}")

    def test(self):
        self.__test() # 调用私有方法
        return f"获取私有属性{self.num1},{self.__num2}"

a = A()
print(a.test())
# print(a.__test()) # 不能调用私有方法，只允许在类里面调用

class B(A):
    pass

b = B()
print(b.test())

# 多继承
class A1:
    def test_a1(self):
        print("test_a1方法")

class B1:
    def test_b1(self):
        print("test_b1方法")

# c同时继承A1和B1
class C(A1,B1):
    pass

c = C()
c.test_a1()
c.test_b1()

# 多继承
class A2:
    def test(self):
        print("test_a2方法")

class B2:
    def test(self):
        print("test_b2方法")

# c同时继承A1和B1
class C(A2,B2):
    pass

c = C()
c.test() # 会优先调用A2，与顺序有关

print(C.__mro__) # (<class '__main__.C'>, <class '__main__.A2'>, <class '__main__.B2'>, <class 'object'>) 调用顺序，先选择自己的类，在查父类，最后查基类

# 多态，以继承和重写父类方法为前提
class A3:
    def test(self):
        print("A3")

class B3(A3):
    def test(self):
        print("B3")

class C3(A3):
    def test(self):
        print("C3")

b = B3()
c = C3()
b.test()
c.test()

