# height = float(input('身高(cm): '))
# weight = float(input(('体重(kg): ')))   
# bmi = weight / (height / 100) ** 2
# print(f'{bmi = :.1f}')
# # if 18.5 <= bmi <24:
# #     print('你的身材很棒')
# # else:
# #     print('你的身材不达标哦')
# if bmi < 18.5:
#     print('你的体重过轻！')
# elif bmi < 24:
#     print('你的身材很棒！')
# elif bmi < 27:
#     print('你的体重过重！')
# elif bmi < 30:
#     print('你已轻度肥胖！')
# elif bmi < 35:
#     print('你已中度肥胖！')
# else:
#     print('你已重度肥胖！')

# status_code = int(input('响应状态码：'))
# if status_code == 400:
#     description = 'Bad Request'
# elif status_code == 401:
#     description = 'Unauthorized'
# else:
#     description='Unknown status Code'
# print('状态码描述:', description)

status_code = int(input('响应状态码：'))
match status_code:
    case 400 | 405: description = 'Invalid Request'
    case 401 | 403 | 404: description = 'Not Allowed'
    case 418: description = 'I am a teapot'
    case 429: description = 'Too many requests'
    case _: description = 'Unknown Status Code'
        
print('状态码描述:', description)

