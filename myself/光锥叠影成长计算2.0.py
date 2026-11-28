while True:
    c = ()
    while True:
        b = input('\n'+'input:')
        if '/' in b and '【' in b and len(b) > 15:
            print('')
            break
    e = b.split('【')
    for i in range(0,len(e)):
        if '】' in e[i]:
            f = e[i]
            g = f.split('】')
            c += (g[0],)
    for i in range(0,len(c)):
        if '/' in c[i]:
            a = ()
            open = 0
            data_str = c[i]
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
