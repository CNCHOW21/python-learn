# 程序停止执行病体是错误信息
from traceback import print_tb

try:
    num = int(input("请输入数字："))
    print(num)
except:
    print("只能输入数字")


# 特定的异常
try:
    num = int(input("请输入数字："))
    print(1/num)
except ValueError:
    print("请输入正确的整数")
except ZeroDivisionError:
    print("被除数不能为0")
else:#没有异常执行
    print("执行成功")
finally:#无论是否成功都执行
    print("执行完成")

print("=="*50)
try:
    num = int(input("请输入数字："))
    print(1/num)
except Exception as e:
    print("未知错误，%s"%e)
else:#没有异常执行
    print("执行成功")
finally:#无论是否成功都执行
    print("执行完成")

print("=="*50)

# 抛出异常
def input_password():
    pwd = input("请输入密码：")

    if len(pwd) >= 6:
        return pwd

    print("主动抛出异常")

    ex = Exception('密码长度不够')
    raise ex

# if __name__ == '__main__':
#     input_password()

# 捕获异常
if __name__ == '__main__':
    try:
        input_password()
    except Exception as e:
        print(e)