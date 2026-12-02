class Student:
    def learn(self, stuname):
        print(f"{stuname}正在学习")

stu = Student()
print(stu)
stu.learn("孙千")

# TypeError: Student.learn() missing 1 required positional argument: 'name'
# 没有实例化
# Student.learn("刘浩存")

Student().learn("赵露思")

# __init__自动执行初始化方法
class Student2:
    def __init__(self, name, age):
        self.name = name # 类的属性
        self.age = age
    def learn(self, stuname):
        print(f"{self.name}和{stuname}正在吃饭呐")

Student2("刘舟", 18).learn("王楚然")

# __repr__魔术方法
class Student3:
    def __repr__(self):
        return f'hahahha'

print(Student3()) # 此时返回的是hahahha，不是对象

# 可见性和属性装饰器
class Student4:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def learn(self, stuname):
        print(f"{self.__name}和{stuname}正在吃饭呐")

stu = Student4("liuhz", 18).learn("林允")
# print(stu.__name) # __name为私有属性，AttributeError: 'NoneType' object has no attribute '__name'
# print(stu._Student4__name) # AttributeError: 'NoneType' object has no attribute '_Student4__name'

# 私有属性
class Student5:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    # 获取私有属性
    @property
    def getname(self):
        return self.__name
    # 修改私有属性
    @getname.setter
    def updatename(self, value):
        self.__name = value or "无名氏"


    def learn(self, stuname):
        print(f"{self.__name}和{stuname}正在吃饭呐")

stu = Student5("多少掉的多",12)
print(stu.getname) # 通过getname方法可以正常获取到私有属性
stu.updatename = "章若楠" # updatename方法修改稀有属性
print(stu.getname)

# 静态方法
class Student6:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @staticmethod
    def get_name():
        return "张馨予"

stu = Student6("周也",12)
print(stu.get_name())

print(Student6.get_name())

# 类方法
class Student6:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    # 类方法的参数必须加cls（class的简写），代表当前的方法属于当前的类
    @classmethod
    def get_name(cls):
        return "张馨予"


# 动态属性
class Student7:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

stu = Student7("liuz", 12)

stu.sex = '男'
print(stu.sex)


# __slots__限制
class Student8:
    __slots__ = ('name', 'age') # 元祖，规定这个类只能有name,age两个属性
    def __init__(self, name, age):
        self.name = name
        self.age = age

stu = Student8("liuz", 12)
# stu.sex = '男'
# print(stu.sex) # AttributeError: 'Student8' object has no attribute 'sex'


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

class wangchuran:
    def height(self, height):
        print(f"身高为{height}")
    def shoe_size(self, size):
        print(f"脚码为{size}")
    def married(self, married):
        print(f"是否结婚：{married}")
    def age(self, age):
        print(f"年龄为{age}")
    def _170cm(self):
        print("身高170cm")

# 继承beauty_girl类
class wangchuran1(beauty_girl):
    def _170cm(self):
        print("身高170cm")

# 继承beauty_girl类
class wangchuran2(wangchuran1):
    def _chunv(self):
        print("周五")

wang =wangchuran2()

wang._chunv()
wang._170cm()
wang.shoe_size("40码")

