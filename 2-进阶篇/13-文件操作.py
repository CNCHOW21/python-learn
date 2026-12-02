"""
1.打开文件
 open（文件路径，model=“”，encoding=“”）
 文件路径：绝对路径和相对路径
"""
import os
open("test.txt")
open("../test.txt") # ../返回上一级目录

f = open("test.txt",mode="r", encoding="utf-8")
# content = f.read()
# print(content)

# print(f.readline()) # 同路径文件/n
# print(f.readline()) # 5/n，会多一个换行符
# print(f.readline().strip()) #4/n
# print(f.readlines()) # ['3\n', '2\n', '1']

# 循环读取
for line in f:
    print(line.strip())

f = open("test1.txt",mode="w", encoding="utf-8") # 文件不存在会自动创建
f.write("lalalallala")
f.close() # 一定要关闭管道

f = open("test2.txt",mode="w", encoding="utf-8") # 文件不存在会自动创建
f.write("lalalalala")
f.write("\n")
f.write("hahahahah")
f.write("\n")
f.close()

f = open("test2.txt",mode="a", encoding="utf-8") # 文件不存在会自动创建，append追加写入，不会清掉原来内容
f.write("yoyoyoyoyoyy")
f.close()

with open("test2.txt",mode="r", encoding="utf-8") as f: # with会自动关闭管道
    print(f.read())


with open("1778385119672.png",mode="rb") as f: print(f.read()) # b指非文字，encoding不能设置

# 文件修改，将a。txt文件的内容读取后，修改放到a_副本。txt，然后将a_副本。txt重命名成a.
# \ 表示代码的换行
with open("test.txt",mode="r", encoding="utf-8") as f1, \
        open("test1.txt",mode="w", encoding="utf-8") as f2:
    for line in f1:
        line = line.strip()
        if line.startswith("1"):
            line = line.replace("1","黑加仑子")
        f2.write(line)
        f2.write("\n")

os.remove("test.txt") # 删除文件
os.rename("test1.txt","test.txt") # 重命名