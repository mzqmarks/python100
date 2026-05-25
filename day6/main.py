# import time
# print("Hello World!")
# time.sleep(1)
'''
每隔1秒输出一次“hello, world”，持续1小时
'''

# import time
# for i in range(10):
#     print(f'"Hello World!" {i}')
#     time.sleep(1)

'''
从1到100的整数求和
'''

# total = 0
# for i in range(1, 11):
#     print(f'正在计算第{i}个数字')
#     total += i
# print(total)

'''
从1 到100的偶数求和
'''
# total = 0
# for i in range(2, 101, 2):
#     # if i % 2 == 0:
#     print(f'正在计算第{i}个数字')
#     total += i
# print(total)

# print(sum(range(2, 101, 2)))


# '''
# 从1到100的整数求和
# '''
# total = 0
# i = 1
# while i <= 50:
#     print(f'正在计算第{i}个数字')
#     total += i
#     i += 1
# print(total)

'''
从1到100的奇数求和
'''
# total = 0
# i = 1
# while i <= 100:
#     print(f'正在计算第{i}个数字')
#     total += i
#     i += 2
#     if(i > 10):
#         break
# print(total)


'''
从1到100的偶数求和
'''
# total = 0
# for i in range(1,101):
#     if i % 2 != 0:
#         continue
#     total += i
# print(total)


'''
打印乘法口诀表
'''

# for i in range(1, 10):
#     for j in range(1, i + 1):
#         print(f'{j} * {i} = {i * j}', end='\t')
#     print()


'''
输入一个大于1的正整数，判断它是否是素数
'''
# num = int(input('请输入一个大于1的正整数： '))
# end = int(num ** 0.5)
# print(f'end: {end}')

# is_prime = True
# for i in range(2, end + 1):
#     if num % i == 0:
#         is_prime = False
#         break
# if is_prime:
#     print(f'{num}是素数')
# else:
#     print(f'{num}不是素数')


# x = int(input('x = '))
# y = int(input('y = '))
# while y % x != 0:
#     x, y = y % x, x
# print(f'最大公约数: {x}')

import random

answer = random.randrange(1, 101)
print(f'猜数字游戏开始.{answer}')
counter = 0
while True:
    counter += 1
    num = int(input('请输入: '))
    if num < answer:
        print('大一点.')
    elif num > answer:
        print('小一点.')
    else:
        print('猜对了.')
        break
print(f'你一共猜了{counter}次.')