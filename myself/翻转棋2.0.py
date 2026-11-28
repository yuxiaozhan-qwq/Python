import random
xylist = []
for x in range(1,6):
    for y in range(10,51,10):
        xylist.append(x+y)
number = []
for x in range(1,6):
    for y in range(10,51,10):
        number.append(str(x+y))
print('''规则介绍：
游戏将会生成一个由0和1构成的5*5表格
选择一个坐标，可以将此坐标及其上下左右的坐标进行0和1之间的互换
游戏最终目标是将表格内全部数字变为1''')
input("请按Enter开始游戏")
XYlist = []
while 0 not in XYlist:
    XYlist = [random.randint(0,1) for i in range(25)]
while 0 in XYlist:
    print("\t1\t2\t3\t4\t5",end="")
    L = 0
    for Y in range(1,6):
        print()
        print()
        print(str(Y),"\t",sep="",end="")
        for X in range(5):
            print(str(XYlist[L]),"\t",sep="",end="")
            L += 1
    print()
    print()
    print("请",sep="",end="")
    while True:
        data = input("输入“XY”轴数值(两位数，如: 34 )")
        if data in number:
            data = int(data)
            print()
            break
        else:
            print()
            print("格式错误，请重新",sep="",end="")
    for w in [0,-10,10,-1,1]:
        dataw = data+w
        if xylist.count(dataw) > 0:
            W = xylist.index(dataw)
            XYlist[W] = 0 if XYlist[W] ==1 else 1
print("\t1\t2\t3\t4\t5",end="")
L = 0
for Y in range(1,6):
    print()
    print()
    print(str(Y),"\t",sep="",end="")
    for X in range(5):
        print(str(XYlist[L]),"\t",sep="",end="")
        L += 1
print('\n'+"you win!")
