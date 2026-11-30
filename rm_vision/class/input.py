import os

INPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")

def main():
    # 先等玩家按 Enter 开始
    input("按 Enter 开始游戏...")

    # 往文件写入开始信号
    with open(INPUT_FILE, "a", encoding="utf-8", buffering=1) as f:
        f.write("__start__\n")
        f.flush()

        print("游戏已开始。输入植物名创建，输入 q 退出。")
        while True:
            try:
                s = input("种植> ")
            except EOFError:
                break
            if s.strip() == "q":
                f.write("q\n")
                f.flush()
                break
            f.write(s + "\n")
            f.flush()

if __name__ == "__main__":
    main()