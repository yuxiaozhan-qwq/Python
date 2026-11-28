while True:
    a = ()
    open = 0
    while True:
        data_str = input('\n'+'input:')
        if '/' in data_str or len(data_str) > 8:
            break
    data_list = data_str.split('/')
    for num in range(0,5):
        tem_str = data_list[num]
        tem_list = tem_str.split('%')
        tem_float = float(tem_list[0])
        a += (tem_float,)
    if len(tem_list) > 1:
        mark = '%'
    else:
        mark = ''
    d = a[1] - a[0]
    for num in range(1,4):
        if d != a[num+1] - a[num]:
            open = 1
            break
    if open == 1:
        print(data_str)
    else:
        print(data_list[0]+'+'+str(d)+mark)
