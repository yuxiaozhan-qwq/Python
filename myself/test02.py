import time
#导入时间库

def animate_to_phrase(phrase, speed=0.02, pause_between_chars=0.1):
    #定义函数  目标语句 遍历时间间隔 拼接字符串时间间隔
    """
    遍历字母从 'a' 到目标字符，逐步构造字符串并逐行输出。
    """
    output = ""
    try:
        for ch in phrase:
            if ch == " ":
                output += " "
                print(output)
                time.sleep(pause_between_chars)
                continue
                #用于识别并添加空格

            start_ord = ord("0")
            target_ord = ord(ch)

            # 遍历从 a 到目标字符
            for cur in range(start_ord, target_ord + 1):
                # 临时显示，累积 + 当前递增的字符
                print(output + chr(cur))
                time.sleep(speed)

            # 最后确认拼接上目标字符
            output += ch
            time.sleep(pause_between_chars)

    except KeyboardInterrupt:
        print("\n(已通过 Ctrl+C 中断动画)")
        #利用报错中断程序

if __name__ == "__main__":
    animate_to_phrase("i am gay", speed=0.01, pause_between_chars=0.2)