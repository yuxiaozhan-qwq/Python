#---------------------------------------------------------------------------导入库

import time
from random import randint
from math import ceil

import os
import sys
import subprocess




#---------------------------------------------------------------------------常量设置

SPEED = 1           # 时间流速
REFRESH = 0.05      # 刷新时间,实际会略高

SLOT_COUNT = 6          # 动态槽数量

# 函数字典  实体名:类
def PROJECTILES_CLASS():
    class_ = {
        '豌豆':Pea,
        '寒冰豌豆':Snow_Pea,
        '阳光':Sun,
    }    
    return class_

def PLANTS_CLASS():
    class_ = {
        '豌豆射手':Peashooter,
        '向日葵':Sunflower,
        '樱桃炸弹':Cherry_bomb,
        '坚果':Wall_nut,
        '寒冰射手':Snow_peashooter,
        '双发射手':Repeater,
        '睡莲':Lily_pad,
        '机枪射手':Gatling_pea,
        '双子向日葵':Twin_sunflower
    }
    return class_




#--------------------------------------------------------------------------- AI 非堵塞输入（双终端·文件版）

# ps:这一块涉及的库还没系统学过,照抄 AI 的
INPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")

_input_file = None
_game_started = False

def start_input_reader():
    """清空并打开输入文件，读指针移到末尾"""
    global _input_file
    open(INPUT_FILE, "w", encoding="utf-8").close()
    _input_file = open(INPUT_FILE, "r", encoding="utf-8")
    _input_file.seek(0, 2)

def launch_input_terminal():
    """在新终端窗口里运行 input.py（兼容含空格路径）"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_script = os.path.join(script_dir, "input.py")
    python = sys.executable

    if os.name == "nt":          # Windows
        # 用 cmd /c 启动，并传一个空标题 "" 占位，避免路径被当成标题
        # 列表传参让 Python 自动处理含空格的路径转义
        subprocess.Popen(
            ["cmd", "/c", "start", "", python, input_script],
            cwd=script_dir,
        )
    else:                         # Linux / macOS
        for term in ("gnome-terminal", "konsole", "xterm",
                     "xfce4-terminal", "terminator", "x-terminal-emulator"):
            try:
                subprocess.Popen([term, "--", python, input_script], cwd=script_dir)
                return
            except FileNotFoundError:
                continue
        if sys.platform == "darwin":
            subprocess.Popen([
                "osascript", "-e",
                f'tell application "Terminal" do script "{python} {input_script}"'
            ])

def read_input_nonblocking():
    """
    非阻塞读取一行输入。
    有输入返回该行（不含换行符、已去空格）；无输入返回 None。
    """
    if _input_file is None:
        return None
    line = _input_file.readline()
    if not line:
        return None
    return line.rstrip("\n").replace(" ", "")




#---------------------------------------------------------------------------发射物类

class Projectiles():
    # 发射物类
    # 这里就 3 种发射物,也不涉及索敌(如生成抛物线用)和运动行为(如抛射)
    # 添加这个类也方便后续(真有后续?)豌豆过火焰树桩

    '''
    atk = int                               # 伤害/阳光
    exercise_method = str                   # 运动方式 (平射,抛射,阳光)
    '''

    __slots__ = ('alive')
    def __init__(self):
        self.alive = False                  # 是否删除实例

    def straight_shoot(self):
        # 平射
        # 但没画面,这里只进行加总伤害
        
        global hurt
        hurt += self.atk
        self.alive = True

    def produce_sun(self):
        # 阳光
        # 应生成一个阳光按抛物线掉落在草坪,等待玩家点击,这里直接给

        global sun
        sun += self.atk
        self.alive = True

    def action(self):
        # 判断调用哪个动作
        
        if self.exercise_method == '平射':
            self.straight_shoot()
        elif self.exercise_method == '阳光':
            self.produce_sun()


class Pea(Projectiles):
    # 普通豌豆类
    # 可能可以加个豌豆作为 3 种豌豆的父类

    atk = 20                                # 伤害/阳光
    exercise_method = '平射'                 # 运动方式 (平射,抛射,阳光)

    __slots__ = ()
    def __init__(self):
        self.alive = False                  # 是否删除实例


class Snow_Pea(Projectiles):
    # 寒冰豌豆类
    # 但是没有减速效果

    atk = 20                                # 伤害/阳光
    exercise_method = '平射'                 # 运动方式 (平射,抛射,阳光)

    __slots__ = ()
    def __init__(self):
        self.alive = False                  # 是否删除实例        


class Sun(Projectiles):
    # 阳光类
    # 实际上还有小阳光

    atk = 25                                # 伤害/阳光
    exercise_method = '阳光'                 # 运动方式 (平射,抛射,阳光)

    __slots__ = ()
    def __init__(self):
        self.alive = False                  # 是否删除实例        




#---------------------------------------------------------------------------植物类

class Plants():
    # 植物类

    '''
    next_plant = folat                       # 下次种植时间 (注意有些植物有开局冷却)
    count = int                              # 种植植物数量

    projectile_type = str                    # 发射物类型
    projectile_quantity = int                # 发射物数量 (ps:三发豌豆,杨桃之类的还得讨论运动行为)
    attack_range = None                      # 攻击/伤害 范围 (ps:在这里没用上,感觉应该通过这个参数写一个索敌方法,然后执行动作方法)
    action_interval = float                  # 攻击速度/生产间隔/准备时间
    sun_cost = int                           # 消耗阳光
    recharge = float                         # 卡片冷却
    planting_location = tuple                # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = str                         # 植物类型 (生产,平射,投射,灰烬,垫脚等. 进行动作规定,但具体实现可能得重构)
    '''

    __slots__ = ('alive', 'hp', 'next_action')
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = None                       # 生命值
        self.next_action = time.monotonic()  # 下次动作时间


    def shoot(self):
        # 生成发射物
        # 实际上应根据 攻击/伤害 范围决定是否执行

        for _ in range(self.projectile_quantity):
            # 未体现发射多次的时间间隔,此为一口气全部射出
            numbered_exampled(self.projectile_type, projectiles_example, PROJECTILES_CLASS())

    def boom(self):
        # 灰烬植物造成伤害

        global hurt
        hurt += 1800
        input_word('樱桃炸弹boom')
        # 目前只有樱桃炸弹,可以加个植物名的类属性来调用,另外窝瓜的'声音'要改一下
        self.alive = True


    def action(self):
        # 判断动作冷却,而后执行动作

        now = time.monotonic()
        if self.next_action != None and now >= self.next_action:
            self.next_action = now + self.action_interval
            if self.plant_type in ('生产', '平射', '投射'):
                self.shoot()
            elif self.plant_type == '灰烬':
                self.boom()
            # 对于坚果,南瓜套在不同生命值有不同插图,可以考虑在这里引用

    @classmethod
    def plant(cls, name):
        # 判断是否可以种植植物

        global sun
        now = time.monotonic()

        if now < cls.next_plant:
            input_word(f'{name}未冷却完毕')
            return
        
        if sun < cls.sun_cost:
            input_word('阳光不足')
            return
        
        if cls.planting_location[0] == 'plant':
            name_parent = cls.planting_location[1]
            if PLANTS_CLASS()[name_parent].count <= 0:
                input_word(f'场上没有{name_parent}')
                return

            num = 1
            while f'{name_parent}{num}' not in plants_example:
                num += 1
            plants_example[f'{name_parent}{num}'].alive = True

        elif '草地' not in cls.planting_location:
            # 目前只有草地地块,写死代码
            input_word(f'{name}不能种植在草地上')
            return
        
        cls.next_plant = now + cls.recharge
        sun -= cls.sun_cost
        numbered_exampled(name, plants_example, PLANTS_CLASS())
        input_word(f'{name}已种植')


class Peashooter(Plants):
    # 豌豆射手类

    next_plant = 0                           # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = '豌豆'                  # 发射物类型
    projectile_quantity = 1                  # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 1.4 / SPEED            # 攻击速度/生产间隔/准备时间
    sun_cost = 100                           # 消耗阳光
    recharge = 7.5 / SPEED                   # 卡片冷却
    planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '平射'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + (0.3 / SPEED) # 下次动作时间


class Sunflower(Plants):
    # 向日葵类

    next_plant = 0                           # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = '阳光'                  # 发射物类型
    projectile_quantity = 1                  # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 24 / SPEED             # 攻击速度/生产间隔/准备时间
    sun_cost = 50                            # 消耗阳光
    recharge = 7.5 / SPEED                   # 卡片冷却
    planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '生产'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + ((randint(300, 1250) / 100) / SPEED) # 下次动作时间


class Cherry_bomb(Plants):
    # 樱桃炸弹类

    next_plant = 35 / SPEED                  # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = None                   # 发射物类型
    projectile_quantity = None               # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 1 / SPEED              # 攻击速度/生产间隔/准备时间
    sun_cost = 150                           # 消耗阳光
    recharge = 50 / SPEED                    # 卡片冷却
    planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '灰烬'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + self.action_interval # 下次动作时间


class Wall_nut(Plants):
    # 坚果类

    next_plant = 20 / SPEED                  # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = None                   # 发射物类型
    projectile_quantity = None               # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = None                   # 攻击速度/生产间隔/准备时间
    sun_cost = 50                            # 消耗阳光
    recharge = 30 / SPEED                    # 卡片冷却
    planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '防御'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 4000                       # 生命值
        self.next_action = None              # 下次动作时间


class Snow_peashooter(Plants):
    # 寒冰射手类

    next_plant = 0                           # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = '寒冰豌豆'              # 发射物类型
    projectile_quantity = 1                  # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 1.4 / SPEED            # 攻击速度/生产间隔/准备时间
    sun_cost = 175                           # 消耗阳光
    recharge = 7.5 / SPEED                   # 卡片冷却
    planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '平射'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + (0.3 / SPEED) # 下次动作时间


class Repeater(Plants):
    # 双发射手类

    next_plant = 0                           # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = '豌豆'                  # 发射物类型
    projectile_quantity = 2                  # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 1.4 / SPEED            # 攻击速度/生产间隔/准备时间
    sun_cost = 200                           # 消耗阳光
    recharge = 7.5 / SPEED                   # 卡片冷却
    planting_location = ('草地', '睡莲', '花盆') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '平射'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + (0.3 / SPEED) # 下次动作时间


class Lily_pad(Plants):
    # 睡莲类

    next_plant = 0                           # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = None                   # 发射物类型
    projectile_quantity = None               # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = None                   # 攻击速度/生产间隔/准备时间
    sun_cost = 25                            # 消耗阳光
    recharge = 7.5 / SPEED                   # 卡片冷却
    planting_location = ('水面')              # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '垫脚'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = None              # 下次动作时间


class Gatling_pea(Plants):
    # 机枪射手类

    next_plant = 35 / SPEED                  # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = '豌豆'                  # 发射物类型
    projectile_quantity = 4                  # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 1.4 / SPEED            # 攻击速度/生产间隔/准备时间
    sun_cost = 250                           # 消耗阳光
    recharge = 50 / SPEED                    # 卡片冷却
    planting_location = ('plant', '双发射手') # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '平射'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + (0.3 / SPEED) # 下次动作时间


class Twin_sunflower(Plants):
    # 双子向日葵类

    next_plant = 35 / SPEED                  # 下次种植时间
    count = 0                                # 种植植物数量

    projectile_type = '阳光'                  # 发射物类型
    projectile_quantity = 2                  # 发射物数量
    attack_range = None                      # 攻击/伤害 范围
    action_interval = 24 / SPEED             # 攻击速度/生产间隔/准备时间
    sun_cost = 150                           # 消耗阳光
    recharge = 50 / SPEED                    # 卡片冷却
    planting_location = ('plant', '向日葵')   # 可种植地块 (草地,水面,屋顶,睡莲,花盆)
    plant_type = '生产'                       # 植物类型 (生产,平射,投射,灰烬,垫脚等)

    __slots__ = ()
    def __init__(self):
        self.alive = False                   # 是否删除实例  
        self.hp = 300                        # 生命值
        self.next_action = time.monotonic() + ((randint(300, 1250) / 100) / SPEED) # 下次动作时间




#---------------------------------------------------------------------------全局变量

# 字典  实体编号:实例
projectiles_example = {}
plants_example = {}

sun = 100               # 阳光数
hurt = 0                # 造成的总伤害

word_queue = []          # 需要打印的语句,嵌套['打印语句', 次数]




#---------------------------------------------------------------------------函数

def numbered_exampled(name, example_dict, class_dict):
    # 给实体编号并生成实例存入字典

    num = 1
    while f'{name}{num}' in example_dict:
        num += 1
    example_dict[f'{name}{num}'] = class_dict[name]()
    if example_dict is plants_example:
        class_dict[name].count += 1


def use_action(examples):
    # 遍历实体动作

    for example in examples.values():
        example.action()


def clean_die(examples):
    # 遍历实体状态,回收死亡实体编号

    dead = []
    for name, example in examples.items():
        if example.alive:
            dead.append(name)
    for name in dead:
        del examples[name]
        if examples is plants_example:
            PLANTS_CLASS()[name.rstrip("0123456789")].count -= 1


def input_name():
    # 读取用户输入,判断是否合法

    name = read_input_nonblocking()
    if name is not None and name != "" and name != "__start__":
        if name == "q":
            os._exit(0)
        elif name in PLANTS_CLASS():
            PLANTS_CLASS()[name].plant(name)
        else:
            input_word(f'{name}不是已有植物')


def get_lines():
    # 输出固定行文本列表

    lines = []
    now = time.monotonic()
    for name, class_ in PLANTS_CLASS().items():

        time_ = class_.next_plant - now
        if time_ > 0:
            time_ = ceil(time_ * 10) / 10
        else:
            time_ = 0

        lines.append(f'{name:<7}{'冷却:' + str(time_):<10}{'数量:' + str(class_.count)}')

    lines.append(f'阳光:{sun}')
    lines.append(f'造成伤害:{hurt}')

    return lines


def input_word(word, time_ = 2):
    # 将持续打印一段时间文字换算为打印到什么时候结束

    global word_queue
    time_ += time.monotonic()
    word_queue.append([word, time_])
    if len(word_queue) > SLOT_COUNT:
        word_queue.pop(0)


def print_word():
    # 打印文字一段时间

    # 清屏
    print("\033[2J\033[H", end="")

    # 固定行
    for line in get_lines():
        print(line)

    # 动态槽
    for word in word_queue:
        print(word[0])
    now = time.monotonic()
    word_queue[:] = [word for word in word_queue if now < word[1]]

    # 补空槽
    for _ in range(max(0, SLOT_COUNT - len(word_queue))):
        print()

    sys.stdout.flush()


def initialize():
    # 初始化,介绍游戏

    global _game_started

    print("介绍语句")
    start_input_reader()          # 先清空 input.txt，再开终端 B
    launch_input_terminal()       # 自动拉起 input.py 终端
    print("已打开输入终端，请在那里按 Enter 开始游戏")
    print("等待开始信号...")

    # 等待开始信号（也走文件通道，不阻塞 input()）
    while not _game_started:
        name = read_input_nonblocking()
        if name == "__start__":
            _game_started = True
        time.sleep(0.05)

    # 初始化种植冷却
    now = time.monotonic()
    for class_ in PLANTS_CLASS().values():
        class_.next_plant += now


def main():
    # -.-

    initialize()
    while True:
        input_name()

        use_action(plants_example)
        use_action(projectiles_example)

        clean_die(plants_example)
        clean_die(projectiles_example)

        print_word()

        time.sleep(REFRESH)




#---------------------------------------------------------------------------运行

if __name__ == "__main__":
    main()