# print('happy year') #输出新年快乐字符串
# print('我要全力以赴学AI')
# name = "王嘉豪"
# age = 20
# favorite_food = "红烧肉"
# age = age + 1
# favorite_play = "清蒸鱼"
# print(name, age, favorite_food)
# zhangsan_age = 30
# print(zhangsan_age,type(zhangsan_age)) #输出：30 <class'int'>
# zhangsan_weight = 70.50
# print(zhangsan_weight,type(zhangsan_weight)) #输出70.5 <class'float>
# zhangsan_decision = True
# print(zhangsan_decision,type(zhangsan_decision)) #输出:True<class'bool'>
# zhangsan_name = '张三'
# print(zhangsan_name,type(zhangsan_name)) #输出；<class'ste'>
# my_age = 20
# my_weight = 55
# i_love_python = True
# my_name = '王嘉豪'
# print(my_age,type(my_age))
# print(my_weight,type(my_weight))
# print(i_love_python,type(i_love_python))
# print(my_name,type(my_name))
# change = input("张三，你想要改变吗？")
# print("张三的回答是："+change)
# new = "明天开始，早上跑步，下午找工作，晚上自学编程"
# print("是："+new)
# name = input("富贵：")
# advise = input("你对我的改变计划有什么建议吗？")
# print(name + "可以:" + advise)
# num1 = float(input('1:'))
# num2 = float(input("2:"))
# print("3:"+str(num1+num2))
# savings_per_month = 1000
# savings_per_year = savings_per_month / 12
# print("一年下来，张三可以存下"+str(savings_per_year)+"元钱")
# distance_float = 5.86
# distance_float = int(distance_float)
# print("张三每天跑步"+str(distance_float)+"公里")
# decision = "True" #张三决定要坚持改变
# print("张三是否坚持改变" + str(bool(decision)))
# #字符串转化为整型
# age_str = "18"
# age_int = int(age_str)
# print(age_int)
# # 浮点型转换为整型
# weight_float = 55
# weight_int = int(weight_float)
# print(weight_int)
# # 字符串转换为布尔型
# study_decison = "True"
# study_bool = bool(study_decison)
# print(study_bool)
# r = float(input('请输入要计算圆的半径;'))
# pi = 3.14
# s = pi * r ** 2
# print(f'圆的面积为:{s}')
# height = float(input('请输入您的身高(m):'))
# weight = float(input('请输入您的体重(kg):'))
# bmi = weight / (height ** 2)
# print(f'您的BMI值为{bmi}')
# days_per_week = 5
# hours_per_day = 1.5
# weeks_per_month = 4
# total_hours = days_per_week * weeks_per_month * hours_per_day
# print("一个月下来，张三至少运动了"+str(total_hours)+"小时.")
# programming_score = 85
# english_score = 90
# need_to_enhance_English = programming_score > english_score
# print("张三是否需要加强英语学习？" + str(need_to_enhance_English))
# weather = "晴天"
# lunch = "沙拉"if weather =="晴天" else "热汤"
# print("张三的午餐选择是:" + lunch)
# # 算术运算符
# resule = 10*5
# print(resule)
# # 比较运算符
# resule = 10<5
# print(resule)
# # 三目运算符
# result = "yes" if 10 > 5 else "no"
# print(result)
# # 定义一个变量，用于接收用户年龄
# age = int(input('请输入您的年龄：'))
# if age < 18:
#     print('你还是一个童工,回去好好学习')
# elif age>=18 and age<=60:
#     print('合法工龄，可以正常工作')
# else:
#     print('您已经到达退休年龄，回家好好休息')
# weather = "rainy"
# if weather == "rainy":
#     print("张三会选择带伞出门。")
# free_time = True
# if free_time:
#         print("张三会选择去健身。")
# else:
#         print("张三会选择学习。")
# weight = 55
# if weight > 80:
#             print("张三选择吃健康食品。")
# elif weight > 60:
#             print("张三吃他喜欢的东西。")
# else:
#             print("张三选择多吃点。")
# # 简单的if判断
# score = 85
# if score >= 60:
#     print("你的成绩及格了!")
# # if-else判断
# weather = "rainy"
# if weather == "sunny":
#     print("今天是个好天气！")
# else:
#     print("出门记得带伞。")
# # if-elif-else判断
# money = 100
# if money > 100:
#     print("要买件好东西！")
# elif money ==100:
#     print("正好够使用。")
# else:
#     print("要节俭一点。")
# import random
# # 第一步：提示输入输入石头剪刀布，0-代表石头，1代表剪刀，2代表布
# player = int(input('请输入您的出拳0-代表石头,1代表剪刀，2代表布：'))
# # 第二步:电脑随机出拳
# computer = random.randint(0,2)
# print(computer)
# #第三步：根据用户以及计算机的出拳判断输赢
# #什么情况,玩家会赢
# #play==0且computer==1 或 player==1且computer==2或player==2且computer==0
# if(player == 0 and computer == 1) or (player == 1 and computer == 2) or (player == 2 and computer == 0):
#     print('玩家获胜')
# elif player == computer:
#     print('平局')
# else:
#     print('电脑获胜')
# for i in range(100):
#     print(f"老婆大人,这是我第{i}次认错")
# import random
# # 第一步:定义一个计数器
# i = 0
# # 第四步: 生成1~10之间的随机数
# secretNum = random.randint(1,10)
# # 第二步: 编写循环条件
# while i < 3:
#     # 第五步:提示用户输入一个数字
#    userNum = int(input('请输入您猜的数字(范围1~10之间'))
# # 第六步:判断用户输入的数字是否与随机数相等
#    if secretNum == userNum:
#     print('恭喜你,猜对了')
#     break
#    elif secretNum > userNum:
#     print('猜大了')
#    elif secretNum > userNum:
#     print('猜小了')
#     # 第三步: 更新计数器
#     i +=1
# # 初始化外层计数器
# j = 1
# # 编写外层循环条件
# while j < 3:
#     #初始化计数器
#     i = 1
#     # 编写循环条件
#     while i <= 3:
#         print('老婆大人，我错了')
#         # 更新计数器
#         i += 1
#         print('刷今天的碗')
#         # 更新外层计数器
#         j += 1
# print("* * * * *")
# print("* * * * *")
# print("* * * * *")
# print("* * * * *")
# print("* * * * *")
# i = 1
# while i <= 5:
#      print("* * * * *")
#      i += 1
# i = 1
# while i <= 5:
#     print("*"*5)
#     i += 1
# i = 1
# while i <= 5:
#     print("* * * * *")
#     j = 1
#     while j <= 5:
#         print("* * * * *")
#         j += 1
#         print("*", end='')
#         j += 1
#         print('')
#         i += 1
# result = 0
# for i in range(1,101):
#     result += i
#     print(f'1~100的和为{result}')
# result = 0
# for i in range(1,101):
#     if i % 2 == 0:
#         result += i
#         print(f'1~100之间所有偶数的和为{result}')
# # 定义变量，用于记录登录次数
# trycount = 0
# #循环3次,因为超过三次就会报错
# for i in range(3):
# #更新登录次数
#     trycount += 1
# #提示用户输入账号与密码
#     username = input('请输入您的登陆账号')
#     password = input('请输入您的登陆密码')
# #判断用户名是否正确
#     if username == 'admin':
#  #判断密码是否正确
#         if password == 'admin888':
#              print('恭喜你登陆成功')
#              break
#     else:
#        print('密码错误')
#        print(f'您还有{3 - trycount}次输入机会')
# else:
#     print('用户名错误')
#     print(f'您还有{3 - trycount}次输入机会')
# #初始化计数器
# i = 0
# #编写循环条件
# while i < 5 :
#     if i == 2:
#         i += 1
#         print('这遍说得不够真诚')
#         continue
#     print('老婆大人，我错了')
#     #更新计数器
#     i += 1
# # 循环结束后，女朋友就原谅我了
# else:
#     print('好开森，女朋友原谅我了...')
# str1 = 'itheima'
# for i in str1:
#         if i == 'e':
#             print('遇e不打印')
#             continue
#         print(i)
# else:
#     print('循环正常结束之后执行的代码')
# for i in range(1,101):
#     print("张三完成了第" + str(i) + "个俯卧撑.")
# knowledge = 0
# while knowledge < 1:
#     print("张三还在学习,他还不会.")
#     knowledge += 0.1 #代表张三在不断学子,知识在积累
# print("张三学会了，他现在会了.")
# for round in range(1,11):
#     print("\n张三开始了第" + str(round) + "轮.")
#     for pushup in range(1,11):
#         print("张三完成了第" + str(pushup) + "个俯卧撑.")
# print("\张三完成了所有的俯卧撑")
# # fatigue = 0
# while True:
#     print("张三继续跑步。")
#     fatigue += 1 # 模拟张三疲劳度的累积
#     if fatigue > 10: # 假设当疲劳度大于10时，张三会觉得累
#         print("张三感到累了，停止跑步。")
#         break # 当张三感到累了，就会退出循环
# chapter = 0
# while True:
#     chapter += 1 #张三开始读新的一章
#     if chapter in [3,5,10]: # 假设第3,5,10是张三已经熟悉的章节
#         print("张三发现这是熟悉的章节，他跳过并继续下一章.")
#         continue # 张三跳过本章，继续下一章的阅读
#     print(f"张三正在读第{chapter}章。")
#     if chapter >= 12: # 张三设定的读完全书的目标是12章
#         print("张三已经读完了全书，他决定休息一会。")
#         break
# # 初始化计数器
# i = 1
# #编写循环外条件
# while i <= 100:
#     #判断
#     if i % 3 == 2 and i % 5 == 3 and i % 7 == 3:
#         print(i)
#     #更新计数器
#     i += 1
# for i in range(1,101):
#     #判断
#     if i % 3 == 2 and i % 5 == 3 and i % 7 == 2:
#         print(i)
# # 定义一个变量n，用于获取学生数量
# n = int(input('请输入学生的数量'))
# # 定义一个变量，用于统计有多少人报数了
# count = 0
# # 开始循环
# for i in range(1,n+1):
#     # 判断数字尾数为7
#     if i % 10 == 7:
#         continue
#     # 判断数值是7的倍数
#     if i % 7 == 0:
#         continue
#     # 如果不满足以上if条件，则对count进行+1操作
#     count += 1
# print(f'{n}个同学，共报数{count}人')
# introducion = "我是张三，我热爱学习！"
# print(introducion)
# friend = "Lii si"
# friend_correct = friend[0] + 'i' + friend[2:]
# print(friend_correct)
# echo = "哈哈哈."
# echo_three_times = echo * 3
# print(echo_three_times)
# # 定义字符串
# str1 = "我是Python初学者."
# str2 = "我将会努力学习！"
# # 连续字符串
# str3 = str1 + str2
# print(str3)
# # 修改字符串
# str4 = 'Helo,world!'
# str5 = '1' + str4[2:]
# print(str5)
# # 复制字符串
# str6 = "Python真好玩!"*3
# print(str6)
# letter = "你好，张三，秘密信息是:Python"
# secret = letter[12:]
# print(secret)
# plan = ["跑步","游泳","健身","瑜伽","骑行","爬山","散步"]
# first_three_days = plan[:3]
# print(first_three_days)
# plan = ["跑步","游泳","健身","瑜伽","骑行","爬山","散步"]
# adjusted_plan = plan[::2]
# print(adjusted_plan)
# # 字符串切片
# text = "Hello,python learners!"
# print(text[0:5])
# # 列表切片
# lst = [1,2,3,4,5,6,7,8,9]
# print(lst[3:7])
# # 步长切片
# lst = [1,2,3,4,5,6,7,8,9]
# print(lst[::2])
# list1 = ['apple','banana','mango']
# # list列表类型支持直接打印
# print(list1)
# # 打印列表的数据类型
# print(type(list1)) # <class'list'>
# # 1.查找某个元素在列表中出现的位置(索引下标）
# list1 = ['apple','banana','pineapple']
# print(list1.index('apple')) # 0
# print(list1.index('peach')) #报错
# # 2.count()方法:统计元素在列表中出现的次数
# list2 = ['刘备','关羽','张飞','关羽','赵云']
# #统计一下关羽这个元素在列表中出现的次数
# print(list2.count('关羽'))
# #3、in方法和notin方法（黑名单系统）
# list3 = ['192.168.1.15','10.1.1.100','172.35.46.128']
# if '10.1.1.100' in list3:
    # print('黑名单IP,禁止访问')
# else:
#     print('正常IP,访问站点信息')
# names = ['孙悟空','唐僧','猪八戒']
# #在列表的尾部追加一个元素"沙僧"
# names.append('沙僧')
# #打印列表
# print(names)
# list1 = ['Tom','Rose','Jack']
# #1、使用extend方法追加元素"Jennify"
# list1.extend("Jennify")
# print(list1)
# #2、建议：使用extend方法两个列表进行合并
# list2 = ['Hack','Jannify']
# list2.extend(['Tom', 'Rose', 'Jack'])
# print(list2)
# names = ['薛宝钗','林黛玉']
# #在薛宝钗和林黛玉之间，插入一个新元素"贾宝玉"
# names.insert(1,'贾宝玉')
# print(names)
# names = ['Tom','Rose','Michael','John']
# #删除Rose
# del names[1]
# #打印列表
# print(names)
# names = ['貂蝉','吕布','董卓']
# del_name = names.pop()
# #或
# del_name = names.pop(1)
# print(del_name)
# print(names)
# fruit = ['apple','banana','mango']
# fruit.remove('banana')
# print(fruit)
# names = ['貂蝉','吕布','董卓']
# #随着故事的发展，人物都gameover
# names.clear()
# # 打印列表
# print(names)
# names = ['貂蝉','大乔','小乔','八戒']
# #修改列表中的元素
# names[3] = '周瑜'
# print(names)
# list2 = [1,2,3,4,5,6]
# list2.reverse()
# print(list2)
# list3 = [10,50,20,30,1]
# list3.sort() #升序(从小到大)
# # 或
# list3.sort(reverse=True)  #降序(从大到小)
# print(list3)
# study_list = ["Python编程","英语","健身"]
# print(study_list)
# #python课程时间安排
# study_schedule = {"Python编程":"每天2小时","英语":"每天1小时","健身":"每周3次"}
# print(study_schedule)
# abilities =set(["沟通能力","解决问题的能力","记忆力","注意力","沟通能力"])
# print(abilities)
# coordinates = ("坚持","勤奋","毅力")
# print(coordinates)
# list_example = [1,2,3,4]# 这是一个列表
# dict_example = {'张三':100,'李四':90} # 这是一个字典
# set_example = {1,2,3,3,4,4} # 这是一个集合
# tuple_example = (10,20,30) # 这是一个元组
# #1、+加号，代表两个序列之间的连接与整合
# str1 = 'hello'
# str2 = 'world'
# print(str1 + str2)
# #2、定义两个列表，对其数据进行整合
# list1 = ['刘备','关羽']
# list2 = ['诸葛亮','赵云']
# print(list1 + list2)
# #3、定义两个元组，对其数据进行整合
# tuple1 = (10,20)
# tuple2 = (30,40)
# print(tuple1 + tuple2)
# #1、字符串与乘号的关系
# print('_' * 40)
# print('python管理系统v1.0')
# print('_' * 40)
# #2、列表与乘号的关系
# list = ['*']
# print(list * 10)
# #3、元组与乘号的关系
# tuplel = (10,)
# print(tuplel * 10)
# ips = ['192.168.10.11','10.1.1.100','172.15.184.31']
# if'10.1.1.100'in ips:
#     print('列表中元素已存在')
# else:
#     print('列表中元素不存在')
# # 定义一个字符串
# str1 = 'hello world'
# print(f'字符串长度为{len(str1)}')
# # 定义一个列表
# list1 = [10,20,30,40,50]
# print(f'列表的长度为{len(list1)}')
# # 定义一个字典
# dict1 = {'name':'哆啦A梦','gender':'male','address':'东京'}
# print(f'字典的长度为{len(dict1)}')
# # 定义一个列表
# list1 = ['吕布','董卓','貂蝉']
# #使用del方法删除董卓
# del list1[1]
# print(list1)
# #定义一个字典
# dict1 = {'name':'白龙马','age':23,'address':'东海龙宫'}
# # 使用del方法删除age
# del dict1['age']
# print(dict1)
# num1 = int(input('请输入第一个数:'))
# num2 = int(input('请输入第二个数:'))
# num3 = int(input('请输入第三个数:'))
# list1 = [num1, num2, num3]
# max_num = max(list1)
# min_num = min(list1)
# print(f'最大值:{max_num}')
# print(f'最小值:{min_num}')
# list1 = [10,20,30,40,50]
# n = 1
# for i in list1:
#     print(f'第{n}个数:{i}')
#     n += 1
#     print('_' * 40)
#     for key,value in enumerate(list1):
#         print(f'第{key+1}个数:{value}')
# #1、定义元组类型的序列
# tuple1 = (10,20,30)
# print(list(tuple1))
# #2、定义一个集合类型的序列
# set1 = {'a','b','c','d'}
# print(list(set1))
# #3、定义一个字典
# dict = {'name':'刘备','age':18,'address':'蜀中'}
# print(list(dict))
# #定义一个列表类型的数据
# list1 = ['a','b','c','d','e','f']
# print(tuple(list1))
# #定义一个集合类型的数据
# set1 = {10,20,30,40}
# print(tuple(set1))
# #定义一个列表类型的数据
# list = ['a','b','c','d','a']
# print(set(list))
# #定义一个元组类型的数据
# tuple1 = (10,20,30,40)
# print(set(tuple1))
# friends = ["小明","小红","小白","小黑"]
# upper_case_friends = [friend.upper() for friend in friends]
# print(upper_case_friends)
# friends_with_duplicates = ["小明","小红","小白","小黑","小红","小明"]
# uniqe_friends = {friend for friend in friends_with_duplicates}
# print(uniqe_friends)
# friends = ["小明","小红","小白","小黑"]
# phone_numbers = ["123","456","789","101"]
# phone_book = {friend: number for friend,number in zip(phone_numbers,friends)}
# print(phone_book)
# # 列表推导式实例
# numbers = [1,2,3,4,5]
# squares = [number**2 for number in numbers]
# print(squares)
# #集合推导式实例
# numbers_with_duplicates = [1,2,2,3,4,4,5,5]
# uniqe_numbers = {number for number in numbers_with_duplicates if len(numbers_with_duplicates)}
# print(uniqe_numbers)
# #字典推导式实例
# keys = ["one","two","three"]
# values = [1,2,3]
# my_dict = {key:value for key,value in zip(keys,values)}
# print(my_dict)
# list1 = [0,0,0,0,0]
# for i in range(4):
#     temp = [0,1,2,3,4]
#     for j in range(5):
#         temp.append(j*i)
#         list1.append(temp)
# print(list1)
# list1 = [[i*j for i in range(5)] for j in range(4)]
# print(list1)
# list1 = [0,1,2,3,4,5,6,7,8,9]
# list2 = [100]
# for i in list1:
#     list2.append(i+100)
# print(list2)
# list1 = ["A","B","C"]
# list2 = ["X","Y","Z"]
# print([x+y for x in list1 for y in list2])
# def add(a,b):
#     return a+b
# result = add(1,2)
# print(result)
# def write_diary(year,month,day):
#     return"{}年{}月{}日".format(year,month,day)
# date = write_diary(2025,7,7)
# print(date)
# def secret_weapon(attack,defense,speed):
#     return{'Attack':attack,'Defense':defense,'Speed':speed}
# weapon = secret_weapon(100,80,120)
# print(weapon)
# #1.定义一个函数，参数为一个数字，返回该数字的平方
# def square(n):
#     return n**2
# # 测试
# print(square(10))
# #2.定义一个函数，参数为一个列表和一个数字，返回列表中所有大于这个数字的数
# def find_bigger_numbers(lst,n):
#     return[i for i in lst if i > n]
# # 测试
# print(find_bigger_numbers([1,2,3,4,5],3))
# def average_num(num1, num2,num3):
#     """average_num函数主要用于生成3个数的平均值，一共有3个参数，num1,num2,num3,
# 要求是整型霍夫典型的数据，其返回结果就是三个数的平均值"""
#     sum = num1+num2+num3
#     # 求平均值
#     return sum/3
# # 请用average_num方法
# # help(averge_num)
# print(average_num(10,20,30))
# def func(str1):
#     # 方法一:对字符串进行翻转操作(切片)
#     str1 = str1[::-1]
#     return str1.replace('.','-')
# #方法二：使用split切割，然后reverse进行翻转
# def func(str1):
#     list1 = str1.split('.')
#     list1.reverse()
#     return'-'.join(list1)
# #调用函数实现字符串翻转拼接
# str1 = '1.2.3.4.5'
# print(func(str1)) # 5-4-3-2-1
# new_life = "生活简单，心灵纯洁" # 全局变量
# def a_day():
#     tasks = "做饭,洗衣,上班,庆祝" # 局部变量
#     print("今天我要做的事情是:",tasks)
#     print("我的新生活口号是:",new_life)
# tasks = a_day()
# print("今天结束后,明天我要做的事情是:",tasks)
# name = "张三" # 全局变量
# def secret_idenity():
#     name = "山东黑老大" # 局部变量
#     print("在特定的圈子中，我依然被称为", name)
#
# secret_idenity()
# print("在公共场合,我被称为", name)
# belief = "生活简单,心灵纯洁" # 全局变量
# def change_belief():
#     global belief
#     belief = "人生就来这一次,用力地活" # 改变全局变量
#     print("我的心人生信念是:",belief)
# change_belief()
# print("我的人生信念变成了:",belief)
# name = "张三"
# def have_fun():
#     name = "山东黑老大"
#     print("在特定的圈子中,我依然被称为",name)
# have_fun()
# print("在公共场合,我被称为",name)
# first_name = "张"
# last_name = "三"
# def make_full_name():
#
#     print("我的全名是:",first_name + last_name)
# make_full_name()
# print("我的姓是:",last_name)
# friends = ("张楠","李橙")
# zhang_nan, li_cheng = friends
# print("我新交的朋友分别是:",zhang_nan,"和", li_cheng)
# schedule = {"morning":"晨练","afternoon":"捡破烂"}
# morning_schedule,afternoon_schedule = schedule.values()
# print("我早上要做的事情是:",morning_schedule)
# print("我下午要做的事情是:",afternoon_schedule)
# findings = {"铜":"5元/千克","铁":"2元/千克"}
# for meta1,price in findings.items():
#     print(f"我发现{meta1}的价格是{price}")
# info = {"name":"张三","age":30,"job":"捡破烂"}
# name,age,job = info.values()
# print(name,age,job)
# power = lambda x: x ** 2
# print("张三使用剑法后的力量:", power(10))
# treasures = ['gold','diamond','jade','gold','ruby','gold']
# gold = list(filter(lambda x: x =='gold', treasures))
# print("张三筛选出的金子有:",gold)
# treasures = ['gold','diamond','jade','gold','ruby','gold']
# upgraded_treasures = list(map(lambda x:x+'-upgraded',treasures))
# print("升级后的宝藏是:",upgraded_treasures)
# treasures = [('gold',10),('diamond',100),('jade',70),('ruby',50)]
# sorted_treasures = sorted(treasures,key=lambda x:x[1],reverse=True)
# print("排序后的宝藏是:",sorted_treasures)
# numbers = [1,2,3,4,5,6,7,8,9,10]
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# print("筛选出的偶数有",even_numbers)
# fruits = ['apple','banana','orange','pear']
# result = list(map(lambda x: '-fruit' + x, fruits))
# print("奖赏字符串之后是",result)
# fruits = [('apple',50),('banana',20),('orange',30),('pear',10)]
# sorted_fruits = sorted(fruits,key=lambda x:x[1],reverse=True)
# print("排序后的水果是:", sorted_fruits)
# 张三打开日记本
# diary = open('diary.txt','w')
# # 张三记录今天的心情和经历
# diary.write('Today,I start a new life. I am going to be a better person')
# # 张三写完日记，关闭日记本
# diary.close()
# # 张三打开日记本
# diary = open('diary.txt','r')
# # 读取日记的内容
# content = diary.read()
# print('张三读到的日记内容是:',content)
# # 关闭日记本
# diary.close()
import os
# # 张三打开老日记
# with open('diary.txt','r') as f:
#     diary = f.readlines()
# # 张三修改日记
# new_diary = ""
# for line in diary:
#     if'better person' in line:
#         line = line.replace('better person','better myself')
#     new_diary += line
# # 张三写下新的日记
# with open('diary.txt','w') as f:
#     f.write(new_diary)
# def write_input_to_file():
#     user_input = input("请输入你的内容:")
#     with open("input.txt", "w") as f:
#         f.write(user_input + '\n')
#     print("你的输入已经写入到文件中.")
# def  read_content_from_file():
#     with open('user_input.txt', 'r') as f:
#         print("文件中的内容是:")
#         print(f.read())
# income = 0
# days = 30
# try:
#     daily_income = income / days
# except ZeroDivisionError:
#     daily_income = 0
#     print("哎呀，这个月没收入。")
# try:
#     with open('diary.txt','r') as f:
#         content = f.read()
# except FileNotFoundError:
#     print("哎呀，日记本找不到了。")
#     content = ""
# class profitTooLowError(Exception):
#     pass
# try:
#     profit = 8 # 利润为8元
#     if profit < 10:
#         raise profitTooLowError('利润太低了')
# except profitTooLowError as e:
#     print("哎呀，这笔生意不做了，", str(e))
# def input_to_int():
#     user_input = input("请输入一个数字:")
#     try:
#         return int(user_input)
#     except ValueError:
#         print("输入的不是数字！")
#         raise
# class Goods:
#     def __init__(self,name,price,quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#     def buy(self,num):
#         if self.quantity < num:
#             self.quantity -= num
#             print(f'购买了{num}件{self.name}')
#         else:
#             print(f'{self.name}库存不足')
#     def ruturn_goods(self,num):
#         self.quantity += num
#         print(f'{self.name}库存增加{num}')
# class VIPCustomer:
#     def __init__(self,vip_id,discount):
#         self.vip_id = vip_id
#         self.discount = discount
#     def buy(self,goods,num):
#         total_price = goods.price * num * self.discount
#         print(f'VIP客户购买了{num}件{goods.name},折扣价为{total_price}')
# vip = VIPCustomer(1001,0.9)
# goods = Goods('冰箱',2000,100)
# vip.buy(goods,1)
# def check_goods(goods):
#     print(f'{goods.name}的库存为{goods.quantity}')
# def run_activity(goods,discount):
#     goods.price = goods.price * discount
# def process_order(goods,num):
#     goods.buy(num)
# goods = Goods('洗衣机', 3000 , 100)
# check_goods(goods)
# run_activity(goods,0.8)
# process_order(goods,1)
# class Student:
#     def __init__(self, name, age,score):
#         self.name = name
#         self.age = age
#         self.score = score
#     def exam(self,add_score):
#         self.score += add_score
#         print(f"{self.name}的分数增加了{add_score}分,现在的分数是{self.score}分。")
#     def study(self,add_score):
#         self.score += add_score
#         print(f"{self.name}的分数增加了{add_score},现在的分数是{self.score}分.")
#     def rest(self):
#         print(f"{self.name}正在休息")
# zhangsan = Student("张三",16,80)
# zhangsan.exam(20)
# zhangsan.study(10)
# zhangsan.rest()