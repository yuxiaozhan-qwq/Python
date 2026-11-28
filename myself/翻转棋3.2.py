from random import randint
from time import sleep

#--------------------------------------------游戏介绍------------------------------------------#

print('''游戏介绍：
游戏将会生成一个由○和●组成的x*y范围的表格
选定一个坐标，将此坐标及其上下左右的坐标进行○和●之间的互换
直到所有的坐标均为●，即为游戏胜利。'''+'\n')

#--------------------------------------------输入范围------------------------------------------#

again = ''
while True:
    while True:
        range_str = input('请'+again+'自定义表格范围(注:格式为 x*y ,大小均为[4,10]):')
        if len(range_str) > 5:              #识别输入是否文本过大
            print('\n\n'+'请不要乱输入!')
            again = '重新'
            continue
        range_list = range_str.split('*')
        if len(range_list) == 2:            #识别‘*’分隔
            break
        else:
            print('\n\n'+'请确保用符号‘*’分隔x和y，且只有一个符号!')
            again = '重新'
    x = range_list[0]
    y = range_list[1]
    try:                                                                 #尝试将x转为int
        x = int(x)
    except:
        print('\n\n'+'请确保x的值为整数，且无任何其他符号!')
        again = '重新'
        continue
    if not (x >= 4 and x <= 10):                                     #识别x值范围
        print('\n\n'+'请确保x的值在[4,10]内!')
        again = '重新'
        continue
    print('x轴的大小为:'+str(x))
    try:                                                         #尝试将y转为int
        y = int(y)
    except:
        print('\n\n'+'请确保y的值为整数，且无任何其他符号!')
        again = '重新'
        continue
    if not(y >= 4 and y <= 10):                              #识别y值范围
        print('\n\n'+'请确保y的值在[4,10]内!')
        again = '重新'
        continue
    print('y轴的大小为:'+str(y))
    break
print('\n'+'已成功记录范围。'+'\n'+'正在生成随机数...'+'\n')

#-------------------------------------------生成随机数-----------------------------------------#

seat_tuple = ()
for Y in range(y,0,-1):
    for X in range(1,x+1):
        seat_tuple += ((X,Y),)                                                          #生成位置坐标元组
while True:
    seat_list = ['1' for i in range(x*y)]
    change_list = [randint(0,1) for i in range(x*y)]
    for index,change in enumerate(change_list):
        if change == 1:
            seat_x = seat_tuple[index][0]
            seat_y = seat_tuple[index][1]
            change_tuple = ((seat_x,seat_y),(seat_x-1,seat_y),(seat_x+1,seat_y),
                            (seat_x,seat_y-1),(seat_x,seat_y+1),)
            for change_seat in change_tuple:
                if seat_tuple.count(change_seat) > 0:
                    WW = seat_tuple.index(change_seat)
                    seat_list[WW] = '0' if seat_list[WW] == '1' else '1'
    if '0' in seat_list:
        break
    print('你太欧了，竟然所有随机数都是1。'+'\n'+'正在重新生成随机数中。'+'\n')              #欧狗去死!!!
print('随机数生成完毕，正在生成表格...'+'\n\n')

#--------------------------------------------生成表格------------------------------------------#

while True:
    long = 0
    Y = y
    X = 1
    for m in range(y):
        print(str(Y),end='')                           #y轴
        Y -= 1
        for n in range(x):
            print('\t',end='')                         #随机数坐标
            print('●' if seat_list[long] == '1' else '○',end='')
            long += 1
        print('\n\n')
    print(' ',end='')
    for i in range(x):
        print('\t'+str(X),end='')                      #x轴
        X += 1
    print('\n\n')

#--------------------------------------------判断胜利------------------------------------------#

    if '0' not in seat_list:
        break

#--------------------------------------------输入坐标------------------------------------------#

    again = ''
    while True:
        while True:
            seat_str2 = input('请'+again+'输入选定坐标(注1:格式为 x，y 中英文逗号均可)'+
                              '\n            (注:输入 0 可获得小提示):')
            if seat_str2 == '0':
                print(seat_tuple[change_list.index(1)])
                continue
            if len(seat_str2) > 5:                                                               #识别输入是否文本过大
                print('\n\n'+'请不要乱输入！')
                again = '重新'
                continue
            seat_list2 = seat_str2.split('，')
            if len(seat_list2) == 2:                                                             #识别‘，’分隔
                break
            seat_list2 = seat_str2.split(',')                                                    #识别‘,’分隔
            if len(seat_list2) == 2:
                break
            print('\n\n'+'请确保用符号‘，’(中英文逗号均可)分隔x和y，且只有一个符号！')
            again = '重新'
        x2 = seat_list2[0]
        y2 = seat_list2[1]
        try:
            x2 = int(x2)                                                       #尝试将x2转为int
        except:
            print('\n\n'+'请确保x的值为整数，且无任何其他符号！')
            again = '重新'
            continue
        if not (x2 >= 1 and x2 <= x):                                          #识别x2值范围
            print('\n\n'+'请确保x的值在表格坐标范围内！')
            again = '重新'
            continue
        try:
            y2 = int(y2)                                                       #尝试将y2转为int
        except:
            print('\n\n'+'请确保y的值为整数，且无任何其他符号！')
            again = '重新'
            continue
        if not (y2 >= 1 and y2 <= y):                                          #识别y2值范围
            print('\n\n'+'请确保y的值在表格坐标范围内！')
            again = '重新'
            continue
        break
    print('输入完毕，正在刷新表格...'+'\n\n')

#--------------------------------------------运算切换------------------------------------------#

    compute_tuple = ((x2,y2),(x2-1,y2),(x2+1,y2),(x2,y2-1),(x2,y2+1),)         #生成切换坐标
    qwq = seat_tuple.index((x2,y2),)
    change_list[qwq] = 0 if change_list[qwq] == 1 else 1
    for seat2 in compute_tuple:
        if seat_tuple.count(seat2) > 0:                                        #判断坐标是否存在
            W = seat_tuple.index(seat2)
            seat_list[W] = '0' if seat_list[W] == '1' else '1'                 #切换选定坐标

#--------------------------------------------游戏胜利------------------------------------------#

print('You win!!!')
sleep(5)



















                              
