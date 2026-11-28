import aiming
def main():
    center = (150, 100)
    targets = [
        (210, 60),
        (90, 140),
        (150, 100),
        (160, 90),
        (161, 89),
    ]
    total_count = 0
    near_count = 0

    for target in targets:
        offset = aiming.calculate_offset(target, center)
        direction = aiming.decide_direction(offset)
        near = aiming.is_near_center(offset)
        
        #print('目标：'+str(target) , '偏差：'+str(offset) , str(direction[0])+'，'+str(direction[1]) , '中心附近：'+str(near) , sep=' | ')
        #感觉还是用print(f'')更直观显示输出变量
        print(f'目标：{str(target):<15} | 偏差：{str(offset):<15} | {direction[0]}，{direction[1]:<8} | 中心附近：{near}')

        total_count += 1
        if near:
            near_count += 1

    print(f'\n本次处理{total_count}个目标，其中{near_count}个位于中心附近。')


if __name__ == '__main__':
    main()