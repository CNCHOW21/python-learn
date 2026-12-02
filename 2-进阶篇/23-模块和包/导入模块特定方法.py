# 导入特定的方法
from 测试1 import say_hello
# 导入类的所有方法和属性
from 测试2 import *
import random

say_hello()

rand = random.randint(1,2)
print(random.__file__) # 类的路径
print(rand)