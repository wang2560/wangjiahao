# dict1 = {'name':'Tom','age':25}
# a,b = dict1
# print(a)
# print(b)
#
# print(dict1[a])
# print(dict1[b])

# a , b = 1,2
# print(a)
# print(b)
#
# a,b = b,a
# print(a)
# print(b)

# def sum_numbers(num):
#
#     if num == 1:
#         return 1
#     return num + sum_numbers(num-1)
#
# result = sum_numbers(3)
# print(result)

# class Washer():
#     def wash(self):
#         print('洗衣服')
#         print(self)
#
# haier = Washer()
# print(haier)
#
# haier.wash()

# class Washer():
#     def wash(self):
#         print('能洗衣服')
#
# haier1 = Washer()

# print(haier)
#
# haier.wash()

# class Washer():
#     def __init__(self,width,height):
#         self.width = width
#         self.height = height
#
#     def print_info(self):
#         print(f'洗衣机的宽度是{self.width},洗衣机的高度是{self.height}')
#
# haier1 = Washer(10,20)
# haier1.print_info()
#
# haier2 = Washer(100,200)
# haier2.print_info()

# class Washer():
#     def __init__(self):
#         self.width = 300
#
#     def __str__(self):
#         return '解释说明:类的说明或对象状态的说明'
#
# haier = Washer()
# print(haier)

# class Washer():
#     def __init__(self):
#         self.width = 300
#     def __del__(self):
#         print('对象已经删除')
# haier = Washer()

# class SweetPotato():
#     def __init__(self):
#         # 被烤的时间
#         self.cook_time = 0
#         # 烤的状态
#         self.cook_state = '生的'
#         # 调料列表
#         self.condiments = []
#
#     def cook(self,time):
#         """烤地瓜方法"""
#         # 1. 先计算地瓜整体烤过的时间
#         self.cook_time += time
#         # 2. 用整体烤过的时间再判断地瓜的状态
#         if 0 <= self.cook_time < 3 :
#             # 生的
#             self.cook_state = '生的'
#         elif 3 <= self.cook_time < 5 :
#             # 半生不熟
#             self.cook_state = '半生不熟'
#         elif 5 <= self.cook_time < 8 :
#             # 熟了
#             self.cook_state = '熟了'
#         elif self.cook_time > 8 :
#             # 烤糊了
#             self.cook_state = '烤糊了'
#
#     def add_condiment(self,condiment):
#         # 用户意愿的调料追加到调料表
#         self.condiments.append(condiment)
#     def __str__(self):
#         return f'这个地瓜被烤过的时间是{self.cook_time},状态是{self.cook_state},调料有{self.condiments}'
#
# # 2. 创建对象并调用对应的实例方法
# digua1 = SweetPotato()
#
# print(digua1)
#
# digua1.cook(2)
# digua1.add_condiment('辣椒面')
# print(digua1)
#
# digua1.cook(2)
# digua1.add_condiment('酱油')
# print(digua1)

# class A(object):
#     def __init__(self):
#         self.num = 1
#
#     def info_print(self):
#         print(self.num)
#
# class B(A):
#     pass
#
# result = B()
# result.info_print()

