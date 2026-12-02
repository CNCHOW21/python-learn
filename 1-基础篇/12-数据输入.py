# input输入语句
# print("请告诉我你是谁？")
# name = input()
# print("你好！我叫%s"%name)


# print("请告诉我你是谁？")
name = input("请告诉我你是谁？")
print("你好！我叫%s"%name)
card_num = input("请告诉我银行卡号：")
print(type(card_num)) #输入默认都是字符串
card_num =int(card_num)
print(type(card_num))
print("你好！银行卡号：%s"%card_num)