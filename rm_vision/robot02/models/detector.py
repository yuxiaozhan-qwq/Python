from random import randint
try:
    from . import config
except :
    import config        #临时测试用


def detect():
    targets = []
    for i in range(randint(0, 3)):
        x = randint(-config.COORD_RANGE, config.COORD_RANGE)
        y = randint(-config.COORD_RANGE, config.COORD_RANGE)
        targets += ((x, y),)
    return targets


if __name__ == '__main__':
    print(f'测试detector模块：{detect()}')
    print(f'测试detector模块：{detect()}')