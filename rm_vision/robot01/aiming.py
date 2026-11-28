def calculate_offset(target, center):
    return target[0] - center[0],target[1] - center[1]


'''想了一下这样写decide_direction有点多此一举了,可读性也差,所以注释掉了,实际运行是正常的

def decide_direction(offset):
    direction_tuple = ('往右看','往下看','往左看','往上看','横向保持','纵向保持')
    return_direction = ()
    
    for i in range(2):
        if offset[i] > 10:
            return_direction += (direction_tuple[0+i],)
        elif offset[i] < -10:
            return_direction += (direction_tuple[2+i],)
        else:
            return_direction += (direction_tuple[4+i],)
    
    return return_direction
'''

def decide_direction(offset):
    offset_x, offset_y = offset

    if offset_x > 10:
        dir_x = '往右看'
    elif offset_x < -10:
        dir_x = '往左看'
    else:
        dir_x = '横向保持'

    if offset_y > 10:
        dir_y = '往下看'
    elif offset_y < -10:
        dir_y = '往上看'
    else:
        dir_y = '纵向保持'

    return dir_x, dir_y

def is_near_center(offset):
    if -10 <= offset[0] <= 10 and -10 <= offset[1] <= 10:
        return True
    else:
        return False


if __name__ == '__main__':
    print('测试calculate_offset:')
    print(calculate_offset((210, 60), (150, 100)))
    
    print('\n测试decide_direction:')
    print(decide_direction((60, -40)))
    
    print('\n测试is_near_center:')
    print(is_near_center((10, -10)))
    print(is_near_center((0, 40)))