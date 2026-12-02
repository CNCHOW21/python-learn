# while循环
time = 1
while time <= 10:
    print(time)
    time = time + 1
    if time == 10:
        break # 结束循环

time = 1
while time <= 10:
    time = time + 1
    if time == 2:
        continue # 停止当前循环，继续执行下一次循环
    print(time)


# for循环，for c in s
s = "你好啊"
for c in s:
    print(c)

# range(10) 从0到10
# range(m,n) 从m数到n，不包含n
# range(m,n,s) 从m数到n，不包含n，每次间隔s
print("=============================")
for i in range(10):
    print(i) # 0,1,2,3,4,5,6,7,8,9

for i in range(4,10):
    print(i) # 4,5,6,7,8,9

for i in range(1,10, 2):
    print(i) # 1,3,5,7,9