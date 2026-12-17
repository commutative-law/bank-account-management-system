class BankAccount:
    def __init__(self, account_id, user_name, id_card_number, balance, frozen="False"):
        self.account_id = account_id
        self.user_name = user_name
        self.id_card_number = id_card_number
        self.balance = float(balance)
        if frozen == "True":# 将字符串的"True"转化为布尔类型的True，False同理
            self.frozen = True
        else:
            self.frozen = False

    def to_line(self):
        # 对象转为一行文本，用于保存到文件
        text_line =f"{self.account_id},{self.user_name},{self.id_card_number},{self.balance},{self.frozen}"
        return text_line

    @staticmethod
    def from_line(text_line):
        # 静态方法：不需要实例也可以调用
        part_list = (text_line.strip()).split(",")
        # strip作用：去掉字符串开头、结尾的空白（空格、换行 `\n`、制表符）
        # split作用：以“，”为标准将其转化为一个列表
        new_account_id = part_list[0]
        new_user_name = part_list[1]
        new_id_card_number = part_list[2]
        new_balance = part_list[3]
        new_frozen = part_list[4]
        return BankAccount(new_account_id, new_user_name, new_id_card_number, new_balance, new_frozen)

class BankSystem():
    FILE_NAME = "bank_data.txt"# 即将存入的文件

    def __init__(self):
        self.account_list = []# 创建一个空列表储存对象
        self.load_from_file()# 文件启动时读取文件内容

    def load_from_file(self):
        # 文件读取
        try:# 尝试读取文件，此做法可以防止系统崩溃
            with open(self.FILE_NAME, "r", encoding="utf-8") as file_object:# 以只读文件打开，并给文件一个别名：file_object
                for line in file_object:# 将整行取出存在变量line中
                    if line.strip() != "":
                        bankaccount = BankAccount.from_line(line)# 将文件的内容转换为账户的对象
                        self.account_list.append(bankaccount)# 将取出的内容储存在属性（__init__)的列表中
        except FileNotFoundError:# 读取文件出现错误
            print("读取失败，可能是文件不存在。")
            pass

    def save_to_file(self):
        # 文件写入
        with open(self.FILE_NAME, "w", encoding="utf-8") as file_object:# 以读写的方式打开文件
            for bankaccount in self.account_list:
                write_text = bankaccount.to_line() + "\n"
                file_object.write(write_text)

    def get_account_by_id(self, account_id):
        # 遍历列表查找
        # 通过遍历__init__中的列表，将里面对象的银行卡号与目标银行卡号对比
        # 返回 对象或者None
        for bankaccount in self.account_list:
            if bankaccount.account_id == account_id:
                return bankaccount
        return None

    def get_account_by_name(self, user_name):
        # 遍历列表查找
        # 通过遍历__init__中的列表，将里面对象的用户名与用户名对比
        # 返回 对象或者None
        for bankaccount in self.account_list:
            if bankaccount.user_name == user_name:
                return bankaccount
        return None

    def create_account(self, account_id, user_name, id_card_number, balance):
        # 创建账户（对象）
        result = self.get_account_by_id(account_id)# 判断该账户是否存在
        if result is not None:
            print("该账户号已经存在！")
            return False
        new_bankaccount = BankAccount(account_id, user_name, id_card_number, balance)
        self.account_list.append(new_bankaccount)# 保存对象
        self.save_to_file()# 写入文件
        print("开户成功")
        return True

    def delete_account(self, account_id):
        #删除账户（对象）
        bankaccount = self.get_account_by_id(account_id)# 判断该账户是否存在
        if bankaccount is None:
            print("账户不存在")
            return False
        self.account_list.remove(bankaccount)#在列表中移除
        self.save_to_file()# 在"w"模式中写入空白内容，覆盖之前已经有的内容以达到销户的效果
        print("销户成功")
        return True

    def modify_account(self, account_id, new_user_name):
        #修改账户信息（用户名）
        bankaccount = self.get_account_by_id(account_id)
        if bankaccount is None:
            print("账户不存在")
            return False
        elif bankaccount.frozen is True:
            print("账户已冻结，不能修改")
            return False
        bankaccount.user_name = new_user_name
        self.save_to_file()
        print("信息修改成功")
        return True

    def deposit(self, account_id, money):
        #存款
        bankaccount = self.get_account_by_id(account_id)
        if bankaccount is None:
            print("账户不存在")
            return False
        if bankaccount.frozen is True:
            print("账户已冻结，不能存款")
            return False
        if money <= 0:
            print("存款金额必须大于0")
            return False
        bankaccount.balance += money
        self.save_to_file()
        print(f"存款成功，当前余额：{bankaccount.balance}")
        return True

    def withdraw(self, account_id, money):
        #取款
        bankaccount = self.get_account_by_id(account_id)
        if bankaccount is None:
            print("账户不存在")
            return False
        elif bankaccount.frozen is True:
            print("账户已冻结，不能取款")
            return False
        if money <= 0:
            print("取款金额必须大于0")
            return False
        if bankaccount.balance < money:
            print("余额不足")
            return False
        bankaccount.balance -= money
        self.save_to_file()
        print(f"取款成功，当前余额：{bankaccount.balance}")
        return True

    def transfer(self, from_account_id, to_account_id, money):
        # 转账，要求两个用户均存在于该系统
        bankaccount_from = self.get_account_by_id(from_account_id)
        bankaccount_to = self.get_account_by_id(to_account_id)
        if bankaccount_from is None or bankaccount_to is None:
            print("转出账户或者转入账户不存在")
            return False
        if bankaccount_from.frozen is True or bankaccount_to.frozen is True:
            print("存在冻结账户，无法转账")
            return False
        if money <= 0:
            print("转账金额必须大于0")
            return False
        if bankaccount_from.balance < money:
            print("转出账户余额不足")
            return False
        bankaccount_from.balance = bankaccount_from.balance - money
        bankaccount_to.balance = bankaccount_to.balance + money
        self.save_to_file()
        print(f"转账完成，转出账户余额：{bankaccount_from.balance}")
        return True

    def freeze_account(self, account_id):
        # 冻结账号
        bankaccount = self.get_account_by_id(account_id)
        if bankaccount is None:
            print("账户不存在")
            return False
        bankaccount.frozen = True
        self.save_to_file()
        print("账户已冻结")
        return True

    def unfreeze_account(self, account_id):
        # 解冻账号
        bankaccount = self.get_account_by_id(account_id)
        if bankaccount is None:
            print("账户不存在")
            return False
        bankaccount.frozen = False
        self.save_to_file()
        print("账户解除冻结")
        return True

    def query(self, search_key, search_type):
        if search_type == "id":
            bankaccount = self.get_account_by_id(search_key)
        else:
            bankaccount = self.get_account_by_name(search_key)
        if bankaccount is None:
            print("没有找到该账户")
            return
        self.show_single(bankaccount)

    def show_single(self, bankaccount):
        #展示用户信息
        if bankaccount.frozen:
            status_text = "已冻结"
        else:
            status_text = "正常"
        print(f"账号：{bankaccount.account_id}\n姓名：{bankaccount.user_name} \n 身份证：{bankaccount.id_card_number}\n余额：{bankaccount.balance} \n状态：{status_text}\n" )

    def sort_by_balance(self):
        #给用户的金额排序（升序）
        length = len(self.account_list)
        if length == 0:
            print("暂无用户信息！！！")
            return False
        # 复制一份，不修改原列表
        temp_list = []
        for bankaccount in self.account_list:
            temp_list.append(bankaccount)
        # 冒泡升序
        for i in range(length):
            for j in range(0, length - i - 1):
                if temp_list[j].balance > temp_list[j + 1].balance:
                    temp = temp_list[j]
                    temp_list[j] = temp_list[j + 1]
                    temp_list[j + 1] = temp
        print("\n===== 按余额升序 =====")
        for bankaccount in temp_list:
            self.show_single(bankaccount)
        return True

def menu():
    #菜单
    print("\n===== 银行账户管理系统 =====")
    print("1. 开户")
    print("2. 销户")
    print("3. 修改账户信息")
    print("4. 查询（账号）")
    print("5. 查询（用户名）")
    print("6. 存款")
    print("7. 取款")
    print("8. 转账")
    print("9. 冻结账户")
    print("10. 解除冻结")
    print("11. 按余额排序")
    print("0. 退出")
    choice = input("请输入选项：")
    return choice

def main():
    bank_system = BankSystem()#建立一个对象（列表）
    while True:
        choice = menu()
        if choice == "0":
            print("退出系统")
            break
        elif choice == "1":
            account_id = input("账户号：")
            user_name = input("用户名：")
            id_card_number = input("身份证号：")
            balance = float(input("开户余额："))
            bank_system.create_account(account_id, user_name, id_card_number, balance)
        elif choice == "2":
            account_id = input("要销户的账号：")
            bank_system.delete_account(account_id)
        elif choice == "3":
            account_id = input("账号：")
            new_user_name = input("新用户名：")
            bank_system.modify_account(account_id, new_user_name)
        elif choice == "4":
            search_key = input("输入账号查询：")
            bank_system.query(search_key, "id")
        elif choice == "5":
            search_key = input("输入用户名查询：")
            bank_system.query(search_key, "name")
        elif choice == "6":
            account_id = input("账号：")
            money = float(input("存款金额："))
            bank_system.deposit(account_id, money)
        elif choice == "7":
            account_id = input("账号：")
            money = float(input("取款金额："))
            bank_system.withdraw(account_id, money)
        elif choice == "8":
            from_account_id = input("转出账号：")
            to_account_id = input("转入账号：")
            money = float(input("转账金额："))
            bank_system.transfer(from_account_id, to_account_id, money)
        elif choice == "9":
            account_id = input("冻结账号：")
            bank_system.freeze_account(account_id)
        elif choice == "10":
            account_id = input("解除冻结账号：")
            bank_system.unfreeze_account(account_id)
        elif choice == "11":
            bank_system.sort_by_balance()
        else:
            print("输入无效，请重新选择")


if __name__ == "__main__":
    main()
