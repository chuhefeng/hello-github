import random

fortunes = [
    "今天会有意想不到的好事发生",
    "适合开始一件拖了很久的事",
    "你的代码今天一次就能跑通",
    "会遇到一个让你会心一笑的瞬间",
    "今天的你格外有灵感,大胆去做吧",
    "记得喝水,抬头看看窗外",
]

print("=== 今日运势 ===")
name = input("请输入你的名字:")
lucky_number = random.randint(1, 99)
fortune = random.choice(fortunes)

print(f"\n你好,{name}!")
print(f"你的幸运数字是:{lucky_number}")
print(f"今日运势:{fortune}")