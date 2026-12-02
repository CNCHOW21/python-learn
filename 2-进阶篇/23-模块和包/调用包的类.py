# 导入包名
# import package
from package import send_message
from package import recieve_message

ret = send_message.send_message("你好啊！")
print(ret)

ret = recieve_message.recieve()
print(ret)