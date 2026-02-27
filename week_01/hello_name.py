
# name = input ("请输入你的名字")
# print("hello",name)
# a = int(input("输入第一个数字"))
# b = int(input("输入第二个数字"))
# print("相加的结果是",a+b)
# print("相减的结果是",a-b)
# print("相乘的结果是",a*b)
# print("相除的结果是",a/b)


# money = int(input("请输入你的工资"))
# if money > 1000:
#     print("吃烧烤")
#     if money > 5000:
#         print("吃大餐")
#     elif money > 2500:
#         print("吃火锅")
# elif money < 1000:
#     print("吃麻辣烫")

# a = 1
# b = 0
# while a <= 2:
#     # print(a)
#     a = 1 + a
#     b = b - a
# print(b)
# # for a in range(1, 58,3):
#     print(a)

lst = ["王伟","王洼","王嘟嘟","王问问","李阿迪"]#

temp = []
for item in lst:
    if item.startswith("王"):
        temp.append(item)

for item in temp:
    lst.remove(item)
print(lst)