# 10 day 常用数组结构之元组


t1 = (35, 12, 98)
t2 = ('骏驰', 45, True, '中国北京')

# print(type(t1))
# print(type(t2))

# print(t2[:2])
# print(t2[::4])

# for elem in t1:
#     print(elem)
 
# print(t1 == (35, 11, 99))

# a = 1, 10, 100
# print(type(a))
# print(a)
# print(a[::-1])

# i, j, k = a
# print(i,j,k)

# a, b, *c = range(1, 10)
# print(a, b, c)

# a,b,c  = [1,10, 100]
# print(a,b,c)

# a, *b, c = 'hello'
# print(a, b, c)
# print(type(b))


# import timeit

# print('%.3f 秒' % timeit.timeit('[1,2,3,4,5,6,7,8,9]', number=10000000))
# print('%.3f 秒' % timeit.timeit('(1, 2, 3, 4, 5, 6, 7, 8, 9)', number=10000000))

infos = ('睿睿', 12, True, '中国China')
print(list(infos))

frts = ['apples', 'pears', 'banana']
print(tuple(frts))




