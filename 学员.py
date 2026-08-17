# 使用列表储存学员信息，每个学员是一个字典

info = [
    {'id':1,'name':'张三','tel':'123456'},
    {'id':2,'name':'李四','tel':'456789'},
    {'id':3,'name':'小明','tel':'147258'},
]
next_id = 4 # 用于添加时自增id

def info_print():
    """
    显示系统菜单
    :return:
    """
print('-'*20)
print('欢迎登陆学生管理系统')
print('1.添加学员')
print('2.删除学员')
print('3.修改学员')
print('4.查询学员')
print('5.显示所有学员')
print('6.退出系统')
print('-'*20)

# 添加学员
def add_info():
    """
    添加学员信息
    :return:
    """
    global next_id # 声明全局变量
    print('-'*20)
    print('添加学员')
    name = input('请输入姓名:')
    tel = input('请输入手机号:')

    # 用字典保存学生信息
    student = {'id':next_id,'name':name,'tel':tel}
    info.append(student)
    print(f'学员添加成功！学员id为:{next_id}')
    next_id += 1 # id自增

# 删除学员
def del_info():
    """
    删除学员信息
    :return:
    """
    print('-'*20)
    print('删除学员')
    del_id = input('请输入要删除学员id:')

    # 遍历列表查找要删除的学员
    for i in info:
        if i['id'] == int(del_id):
            info.remove(i)
            print('删除成功')
            return
    print('没有找到该学员')

    # 修改学员信息
def modify_info():
    """
    修改学员信息
    :return:
    """
    print('-'*20)
    print('修改学员信息')
    modify_id = input('请输入要修改学员ID:')
    # 用遍历查找要修改的学员
    for i in info:
        if i['id'] == int(modify_id):
            name = input('请输入新的姓名:')
            tel = input('请输入新手机号:')
            i['name'] = name
            i['tel'] = tel
            print('修改成功')
            return
    print('没有找到该学员')
    # 查询学员信息
def search_info():
    """
    查询学员信息
    :return:
    """
    print('-'*20)
    print('查询学员信息')
    search_name = input('请输入要查询学员的姓名:')
    # 遍历列表查找
    for i in info:
        if i['name'] == search_name:
            print(f"学号:{i['id']}\t姓名:{i['name']}\t手机号:{i['tel']}")
            return
    print('没有找到该学员')

    # 显示所有学员信息
def print_all():
    """
    显示所有学员信息
    :return:
    """
    print('-'*20)
    print('显示所有学员信息')
    print('学号\t姓名\t手机号')
    for i in info:
        print(f'{i["id"]}\t{i["name"]}\t{i["tel"]}')

        # 退出系统
while True:
    # 显示功能界面
    info_print()
    # 用户选择功能
    user_num = input('请选择您需要的功能序号:')
    if user_num == '1':
        add_info()
    elif user_num == '2':
        del_info()
    elif user_num == '3':
        modify_info()
    elif user_num == '4':
        search_info()
    elif user_num == '5':
        print_all()
    elif user_num == '6':
        # 退出系统
        exit_flag = input('确定要退出吗? yes or no')
        if exit_flag == 'yes':
            print('感谢使用再见')
            break
    else:
        # 输入1-6以外的数字，提示用户
        print('输入有误请重新输入')