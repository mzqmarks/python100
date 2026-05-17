# f=float(input('请输入华氏温度'))
# c = (f - 32) / 1.8
# # print('%.1f华氏度 = %.1f摄氏度' % (f, c))
# print(f'{f: .1f}华氏度 = {c: .1f}摄氏度')

# radius = float(input('请输入圆的半径'))
# perimeter = 2 * 3.1416 * radius
# area = 3.1416 * radius * radius
# print(f'周长={perimeter: .1f}')
# print('面积：% .2f' % area)


# import math
# radius = float(input('请输入圆的半径'))
# perimeter = 2 * math.pi *radius
# area = math.pi * radius ** 2
# print(f'周长={perimeter=}')
# print(f'面积：{area= }')


year = int(input('请输入年份：'))

is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0
print(f'{is_leap = }')