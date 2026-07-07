import random

# 生成随机数
target_number = random.randint(1, 10)
guess_number = 0

print("猜数字 1到10.")
while True:
    user_guess = input("输入你的猜测：")

    if not user_guess.isdigit():
        print("请输入有效数字")
        continue
    guess = int(user_guess)
    if guess < 1 or guess > 10:
        print("请输入1到10中的数字")
        continue
    guess_number = guess_number + 1
    if guess > target_number:
        print("猜大了，再猜一次")
    elif guess < target_number:
        print("猜小了，再猜一次")
    else:
        print(f"猜对了,你共猜了{guess_number}次")
        break
