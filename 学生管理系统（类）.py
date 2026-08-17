class StudentSystem:
    """学员管理系统类"""
    def __init__(self):
        """初始化数据"""
        self.info = [
            {'id': 1, 'name': '张三', 'tel': '123456'},
            {'id': 2, 'name': '李四', 'tel': '456789'},
            {'id': 3, 'name': '小明', 'tel': '147258'}
        ]
        self.next_id = 4 # 用于添加时自增id
    def print_info(self):
        """显示系统功能菜单"""
        print('-' * 20)
        print('欢迎登陆学生管理系统')
        print('1:添加学员')
        print('2:删除学员')
        print('3:修改学员信息')
        print('4:查询学员信息')
        print('5:显示所有学员信息')
        print('6:退出系统')
        print('-' * 20)
    def add_info(self):
        """添加学员信息"""
        print('-' * 20)
        print('添加学员')
        name = input('请输入姓名:')
        tel = input('请输入手机号:')
        # 用字典保存学生信息
        student = {'id': self.next_id, 'name': name, 'tel': tel}
        self.info.append(student)
        print(f'学员添加成功！学员id为{self.next_id}')
        self.next_id += 1  # 添加完成后ID自增
    def del_info(self):
        """删除学员信息"""
        print('-' * 20)
        print('删除学员')
        del_id = input('请输入要删除学员的ID')
        # 遍历列表查找要删除的学员
        for i in self.info:
            if i['id'] == int(del_id):
                self.info.remove(i)
                print('删除成功')
                return
        print('没有找到该学员')
    def modify_info(self):
        """修改学员信息"""
        print('-' * 20)
        print('修改学员信息')
        modify_id = input('请输入要修改学员ID')
        # 遍历列表查找要修改的学员
        for i in self.info:
            if i['id'] == int(modify_id):
                name = input('请输入新的姓名')
                tel = input('请输入新的手机号')
                i['name'] = name
                i['tel'] = tel
                print('修改成功')
                return
        print('没有找到该学员')
    def search_info(self):
        """查询学员信息"""
        print('-' * 20)
        print('查询学员信息')
        search_name = input('请输入要查询的学员姓名')
        # 遍历列表查找
        for i in self.info:
            if i['name'] == search_name:
                print(f'学号:{i["id"]}\t姓名:{i["name"]}\t手机号:{i["tel"]}')
                return
        print('没有找到该学员')
    def print_all(self):
        """显示所有学员信息"""
        print('-' * 20)
        print('显示所有学员信息')
        print('学号\t姓名\t手机号')
        for i in self.info:
            print(f'{i["id"]}\t{i["name"]}\t{i["tel"]}')
    def run(self):
        """运行主程序"""
        while True:
            # 1. 显示功能界面
            self.print_info()
            # 2. 用户选择功能0
            user_num = input('请选择您需要的功能序号')
            # 3. 根据用户选择，执行不同的功能
            if user_num =='1':
                self.add_info()
            elif user_num == '2':
                self.del_info()
            elif user_num == '3':
                self.modify_info()
            elif user_num == '4':
                self.search_info()
            elif user_num == '5':
                self.print_all()
            elif user_num == '6':
                # 退出系统
                exit_flag = input('你确定要退出吗？yes or no:')
                if exit_flag == 'yes':
                    print('感谢使用，再见！')
                    break
            else:
                # 输入1-6以外的数字，提示用户
                print('输入有误，请重新输入')
# ---------- 程序入口 ----------
if __name__ == '__main__':
    # 创建系统对象
    system = StudentSystem()
    # 运行系统
    system.run()