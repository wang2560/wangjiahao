# a = 1
# print(type(a))
# print(type(str(a)))
# print(type(float(str(a))))
#
#
# num1 = 1
# str1 = '10'
# print(type(float(num1)))  # float 浮点型
# print(float(num1))  # 1.0
#
# print(float(str1))  # 10.0
#
# print(type(str(num1)))  # str 数据转换成字符串
#
# list1 = [10,20,30]
# print(tuple(list1))  #讲一个序列转换成元组
#
# t1 = (100,200,300)  # 将序列转换成列表
# print(list(t1))


# age = 18
#
# if age >= 18:
#     print('已经成年，可以上网')
#
# age = int(input('请输入你的年龄:'))
#
# if age >= 18:
#     print(f'您输入的年龄是{age}, 已经成年，可以上网')
# else:
#     print("未成年不能上网")
# age = int(input('请输入您的年龄:'))
#
# if age >= 18:
#     print(f'您输入的年龄是{age},已经成年，可以上网')
# else:
#     print(f'您输入的年龄是{age},小朋友回家写作业去')

# name = input("请输入用户名:")
# password1 = input("请输入密码:")
# password2 = input("请再次输入密码:")
# if password1 == password2:
#     print("登陆成功!欢迎你," + name)
# else:
#     print("登陆失败!两次密码输入不一致。")

# age = int(input('请输入您的年龄'))
# if age < 18:
#     print(f'您输入的年龄是{age},童工')
#
# elif (age >= 18 and (age <= 60)):
#     print(f'您输入的年龄是{age},合法')
#
# elif age > 60:
#     print(f'您输入的年龄是{60},退休')

# money = 0
# seat = 1
# if money == 1:
#     print('土豪,请上车')
#     if seat == 1:
#         print('有空座,坐下了')
#     else:
#         print('没有空座,站着等...')
# else:
#     print('朋友,没带钱,跟着跑,跑快点')

# import random
#
# player = int(input('请出拳:0--石头: 1--剪刀: 2--布:'))
# computer = random.randint(0,2)
#
# if ((player == 0) and (computer == 1)) or ((player == 1) and (computer == 2)) or ((player == 2) and (computer == 0)):
#     print('玩家获胜,哈哈哈哈')
#
# elif player == computer:
#     print('平局,别走,再来一局')
#
# else:
#     print('电脑获胜')

# a = 1
# b = 2
#
# c = a if a > b else b
#
# if a > b:
#     print(a)
# else:
#     print(b)
# i = 1
# while i <= 5:
#     print('媳妇我错了')
#     i += 1

# i = 0
# while i < 5:
#     print('媳妇我错了')
#     i += 1
#
# print('原谅你了')

# i = 1
# result = 0
# while i <= 100:
#     result = result + i
#     i += 1
# print(result)

# i = 1
# result = 0
# while i <= 100:
#     if i % 2 == 0:
#         result += i
#     i += 1
# print(result)

# i = 1
# while i <= 5:
#     if i == 4:
#         print('吃饱了,不吃了')
#         break
#     print(f'吃了第{i}个苹果')
#     i += 1

# i = 1
# while i <= 5:
#     if i == 3:
#         print('吃出一个大虫子,这个苹果不吃了')
#         i += 1
#         continue
#     print(f'吃了第{i}个苹果')
#     i += 1

# j = 0
# while j < 3:
#     i = 0
#     while i < 3:
#         print('媳妇儿，我错了')
#         i += 1
#     print('刷晚饭的碗')
#     print('一套惩罚结束-----')
#     j += 1

# j = 0
# while j < 5:
#     i = 0
#     while i < 5:
#         print('*', end='')
#         i += 1
#     print('')
#     j += 1

# j = 0
# while j < 5:
#     i = 0
#     while i <= j:
#         print('*', end='')
#         i += 1
#     print()
#     j += 1

# j = 1
# while j <= 9:
#     i = 1
#     while i <= j:
#         print(f'{i} * {j} = {i * j}', end='\t')
#         i += 1
#     print()
#     j += 1

# str1 = 'itheima'
# for i in str1:
#     if i == 'e':
#         break
#     print(i)

# i = 1
# while i <= 5:
#     print('媳妇儿，我错了')
#     i += 1
# else:
#     print('媳妇儿原谅我了，真开心')

# str1 = '012345678'
# print(str1[2:5:1])
# print(str1[2:5:2])
# print(str1[2:5])
# print(str1[:5])
# print(str1[2:])
# print(str1[:])
#
# print(str1[::-1])
# print(str1[-4:-1])
#
# print(str1[-4:-1:1])
# print(str1[4:9:1])
# print(str1[-5:9:1])
# print(str1[0:1:1])
# print(str1[2:3:1])
# print(str1[4:5:1])

# mystr = "hello world and itcast and itheima and python"
# new_str = mystr.replace('and','he')
# new_str = mystr.replace('and','he',1)
# new_str = mystr.replace('and','he',10)
# print(new_str)
# list1 = mystr.split('and')
# print(list1)
# mylist = ['aa','bb','cc']
# new_str = '...'.join(mylist)
# print(new_str)

# name_list = ['Tom','Lily','Rose',1,["a","b","c"]]
#
# print(name_list)
#
# print(name_list[1])
# print(name_list[0])
# print(name_list[4][2])

# name_list = ['Tom','Lily','Rose']
# print(name_list.index('Tom'))
# print(name_list.count('Tom'))
# print(len(name_list))

# print('TOM' in name_list)
# print('Toms' not in name_list)

# name = input('请输入您的邮箱账号名:')
# if name in name_list:
#     # 提示用户已存在
#     print(f'您输入的名字是{name},此用户名已存在')
# else:
#     # 提示可以注册
#     print(f'您输入的名字是{name},可以注册')

# name_list.append('xiaoming')
# name_list.append(11,22)
# print(name_list)

# name_list.extend(['xiaoming','xiaohong'])
# print(name_list)

# name_list.insert(1,'aaa')
# print(name_list)

# name_list = [['Tom','Lily','Rose'],['张三','李四','王五'],['xiaohong','xiaoming','']]

# for i in name_list:
#     print(i)
# print(name_list[2][0])

# import random
# teachers = ['A','B','C','D','E','F','G','H']
# offices = [[],[],[]]
# for i in range (len(teachers)):
#     num = i % 3
#     offices[num].append(teachers[i])
# print(offices)

# s1 = {10,20}
# s1.add(100)
# print(s1)

# name_list = [1,2,3,4,2,2,2,3,4,5]
# name_set = set(name_list)
# print(name_set)
# for i in name_set:
#     print(name_list.count(i))

# dict1 = {'name':'Tom','age':20,'gender':'男'}
# dict1['id'] = 110
# print(dict1)
# dict1['name1'] = 'Rose'
# print(dict1)

# for item in dict1.items():
#     print(item[0])

# for key,value in dict1.items():
#     print(f'{key}:{value}')

# list1 = []
# for i in range(10):
#     list1.append(i)
# print(list1)
#
# list1 = [i for i in range(10)]
# print(list1)

# list1 = [i for i in range(0,10,2)]
# print(list1)
#
# list2 = []
# for i in range(10):
#     if i % 2 == 0:
#         list2.append(i)
#
# list3 = [i for i in range(10) if i % 2 == 0]

# dict1 = {i: i**2 for i in range(1,5)}
# print(dict1)

# def sel_func():
#     print('显示余额')
#     print('存款')
#     print('取款')
#
# print('恭喜您登陆成功')
# sel_func()
# print('您的余额是1000000')
# sel_func()
# print('取了100元钱')
# sel_func()

# def print_line():
#     print('_'*20)
# for i in range(5):
#     print_line()

# def return_num():
#     return 100 , 200
# result = return_num()
# print(result)
# num1, num2 = return_num()
# print(num1)
# print(num2)