#---------------------------------------------------------------------------导入库
import time




#---------------------------------------------------------------------------常量设置
SPEED = 1           # 时间流速
REFRESH = 0.05      # 刷新时间




#---------------------------------------------------------------------------发射物类
class Projectiles():
    # 这里就 3 种发射物,也不涉及索敌(如生成抛物线用)和运动行为(如抛射)

    __slots__ = ('atk')
    def __init__(self):
        self.atk = None                     # 伤害/阳光
        self.exercise_method = None         # 运动方式 (抛物线之类的)

    def shoot(self):
        # 平射

        pass

    def action(self):
        # 目前只有平射可以调用,阳光应该写一个小抛物线到草坪

        pass


class Pea(Projectiles):
    # 豌豆

    __slots__ = ()
    def __init__(self):
        self.atk = 20


class Snow_Pea(Projectiles):
    __slots__ = ()
    pass


class Sun(Projectiles):
    __slots__ = ()
    pass




#---------------------------------------------------------------------------植物类
class Plants():
    __slots__ = ('hp', 'projectile_type', 'projectile_quantity', 'attack_range', 'start_time', 
                 'action_interval', 'sun_cost', 'recharge', 'planting_location', 'plant_type')
    def __init__(self):
        self.hp = None                       # 生命值
        self.projectile_type = None          # 发射物类型
        self.projectile_quantity = None      # 发射物数量 (ps:三发豌豆,杨桃之类的还得讨论运动行为)
        self.attack_range = None             # 攻击/伤害 范围 (ps:在这里没用上,感觉应该通过这个参数写一个索敌方法,然后执行动作方法)
        self.start_time = time.monotonic()   # 动作开始时间
        self.action_interval = None          # 攻击速度/生产间隔/准备时间 (这里第一次动作就需要完整等完时间,实际上不应该)
        self.sun_cost = None                 # 消耗阳光
        self.recharge = None                 # 卡片冷却
        self.planting_location = None        # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
        self.plant_type = None               # 植物类型 (生产,平射,投射,灰烬,垫脚等. 进行动作规定,但具体实现可能得重构)

    def shoot(self):
        # 实际上应根据 攻击/伤害 范围决定是否执行

        for _ in range(self.projectile_quantity):
            # 未体现发射多次的时间间隔,此为一口气全部射出
            numbered_exampled(self.projectile_type, projectiles_example, PROJECTILES_CLASS)

    def boom(self):
        pass

    def action(self):
        # 判断动作冷却,而后执行动作

        time_df = time_difference(self.start_time)
        if time_df >= self.action_interval:
            self.start_time = time.monotonic()
            if self.plant_type in ('生产', '平射', '投射'):
                self.shoot()
            elif self.plant_type == '灰烬':
                pass
            # 对于坚果,南瓜套在不同生命值有不同插图,可以考虑在这里引用


class Peashooter(Plants):
    # 豌豆射手
    __slots__ = ()
    def __init__(self):
        self.hp = 300                        # 生命值
        self.projectile_type = '豌豆'         # 发射物类型
        self.projectile_quantity = 1         # 发射物数量
        self.attack_range = None             # 攻击/伤害 范围
        self.start_time = time.monotonic()   # 动作开始时间
        self.action_interval = 1.4           # 攻击速度/生产间隔/准备时间
        self.sun_cost = 100                  # 消耗阳光
        self.recharge = 7.5                  # 卡片冷却
        self.planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
        self.plant_type = '平射'              # 植物类型 (生产,平射,投射,灰烬,垫脚等)




#---------------------------------------------------------------------------全局变量
PROJECTILES_CLASS = {
    '豌豆':Pea,
    '寒冰豌豆':Snow_Pea,
    '阳光':Sun,
}

PLANTS_CLASS = {
    '豌豆射手':Peashooter,
}

projectiles_example = {}

plants_example = {}

sun = 100

hurt = 0




#---------------------------------------------------------------------------函数
def decided(name):
    # 判断传入实体的类,而后调用生成实例
    # 实际上 projectiles 是系统生成,不用判断直接生成即可

    if name in PLANTS_CLASS:
        numbered_exampled(name, plants_example, PLANTS_CLASS)
    elif name in PROJECTILES_CLASS:
        numbered_exampled(name, projectiles_example, PROJECTILES_CLASS)
    else:
        pass # 不合法


def numbered_exampled(name, example_dict, class_dict):
    # 给实体编号并生成实例存入字典

    num = 1
    while f'{name}{num}' in example_dict:
        num += 1
    example_dict[f'{name}{num}'] = class_dict[name]()


def time_difference(start_time):
    # 根据时间流速换算时间差

    return (time.monotonic() - start_time) * SPEED


def use_action(examples):
    # 遍历实体动作

    for example in examples.values():
        example.action()


def main():
    while True:
        use_action(plants_example)
        use_action(projectiles_example)
        time.sleep(REFRESH)




#---------------------------------------------------------------------------运行
if __name__ == "__main__":
    main()