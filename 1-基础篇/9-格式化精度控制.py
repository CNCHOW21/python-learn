# m.n控制数据的宽度和精度，m控制宽度，n控制小数点精度
num1 = 11.2323
num2 = 11.2363

print("num1=%2.2f" %num1) # num1=11.23 宽度m=2,精度n=2
print("num1=%7.2f" %num1) # num1=  11.23 宽度m大于实际长度，空格补充
print("num1=%1.2f" %num1) # num1=11.23 宽度m小于实际长度，不生效
print("num2=%2.2f" %num2) # num2=11.24 自动四舍五入
print("num2=%2.8f" %num2) # num2=11.23630000 精度n大于实际长度，0补充