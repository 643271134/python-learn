# from curses.ascii import isdigit
# from gettext import find
# from http.cookiejar import uppercase_escaped_char
# from operator import index
# from pydoc import stripid, replace
# from shlex import join
from week_01.hello_name import item

# print("hello,python world!")# 第一天的练习，输出一句话      "")
# from os import name, lstat
# from sys import flags
#
# # day1_examples.py
# # 变量与类型
# a = 10                #int
# b = 3.14              #flost
# s = "hello"           # str
# flags = True          # bool
#
# print("a",a,"b",b,"s",s,flags)
#
# #  简单输入
# name = input("请输入你的名字")
# # print("你好",name)
# print("相加的结果是",a+b)
# print("相减的结果是",a-b)
# print("相乘的结果是",a*b)
# print("相除的结果是",a/b)


字符串
upper 将字符串中的小写字母转换为大写字母  upper()
lower 将字符串中的大写字母转换为小写字母  lower()
strip  去掉两端的空格
replace 替换字符串中的某些内容  replace("old","new")
stlit 按照指定的分隔符将字符串分割成列表  split(",")  split()默认以空格分割
range 生成一个整数序列，常用于循环  range(start, end, step)

find 查找字符串中某个子串的位置，返回索引，如果找不到返回-1  find("sub")
index 查找字符串中某个子串的位置，返回索引，如果找不到抛出异常  index("sub")
startswith 判断字符串是否以指定的子串开头，返回布尔值  startswith("sub")
isdigit 判断字符串是否只包含数字，返回布尔值  isdigit()

len 计算字符串的长度  len(s)
join 将可迭代对象中的元素连接成一个字符串，元素之间使用指定的分隔符  ",".join(list)
for 循环遍历字符串中的每个字符  for char in s:
while 循环根据条件重复执行代码块  while condition:
in 判断一个元素是否在字符串中，返回布尔值  "sub" in s
items() 返回字符串中的字符和对应的索引  enumerate(s)
temp = []

lst = [1, 2, 3, 4, 5]
lst.append(6)
lst.insert(0, 0)
lst.extend ([7, 8, 9])
lst.pop(7)
lst.remove(1)
lst[3] = 10
lst.sort()
lst.sort(reverse=True)

print(lst)  # 输

lst = ["王伟","王洼","王嘟嘟","王问问","李阿迪"]#
for i in range(len(lst)):
    item = lst[i]
    if item.startswith("王"):
        new_name = "刘" + item[1:]
        print(new_name)
        lst[i] = new_name
print(lst)

lst = ["王伟","王洼","王嘟嘟","王问问","李阿迪"]#
temp = []
for item in lst:
    if item.startswith("王"):
        temp.append(item)
for item in temp:
    lst.remove(item)
print(lst)