class BankAccount:
    def __init__(self, account_id, user_name, id_card_number, user_sex,balance, frozen="False"):
        self.account_id = account_id
        self.user_name = user_name
        self.id_card_number = id_card_number
        self.user_sex=user_sex
        self.balance = float(balance)
        if frozen == "True":# 将字符串的"True"转化为布尔类型的True，False同理
            self.frozen = True
        else:
            self.frozen = False

    def to_line(self):
        # 对象转为一行文本，用于保存到文件
        text_line =f"{self.account_id},{self.user_name},{self.id_card_number},{self.user_sex},{self.balance},{self.frozen}"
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
        new_user_sex = part_list[3]
        new_balance = part_list[4]
        new_frozen = part_list[5]
        return BankAccount(new_account_id, new_user_name, new_id_card_number, new_user_sex, new_balance, new_frozen)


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
        except Exception as e:
            print(f"读取文件失败：{e}")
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

    def create_account(self):
        # 创建账户（对象）
        new_bankaccount = None# 记录新创建的对象，写入文件失败时需要撤销
        try:# 捕获输入或写入文件时的异常，防止程序直接崩溃
            account_id = input("账户号：")
            user_name = input("用户名：")
            id_card_number = input("身份证号：")
            user_sex = input("性别：")
            balance = float(input("开户余额："))# 若输入的不是数字会抛出ValueError
            if balance < 0:
                print("开户余额不能为负数！")
                return False
            exist_account = self.get_account_by_id(account_id)# 判断该账户是否存在
            if exist_account is not None:
                print("该账户号已经存在！")
                return False
            new_bankaccount = BankAccount(account_id, user_name, id_card_number, user_sex, balance)
            self.account_list.append(new_bankaccount)# 保存对象
            self.save_to_file()# 写入文件
            print("开户成功")
            return True
        except ValueError:
            print("开户失败：开户余额必须是数字！")
            return False
        except Exception as e:# 其它未知异常，比如文件被占用、没有写入权限
            print(f"开户失败：{e}")
            if new_bankaccount is not None and new_bankaccount in self.account_list:
                self.account_list.remove(new_bankaccount)# 回滚，保证内存中的列表和文件内容一致
            return False
        

    def delete_account(self):
    # 删除账户（对象）
        bankaccount = None        # 记录被删除的对象，写入文件失败时需要放回
        index = None              # 记录原来的位置，回滚时插回原处
        try:
            account_id = input("要销户的账号：")
            bankaccount = self.get_account_by_id(account_id)
            if bankaccount is None:
                print("账户不存在")
                return False
            index = self.account_list.index(bankaccount)  # 记录原来的位置，回滚时插回原处
            self.account_list.remove(bankaccount)
            self.save_to_file()
            print("销户成功")
            return True
        except Exception as e:
            print(f"销户失败：{e}")
            if bankaccount is not None and index is not None:
                self.account_list.insert(index, bankaccount)   # 放回原位置
            return False
        
    def modify_account(self):
        #修改账户信息（用户名）
        old_user_name = None
        try :
            account_id = input("账号：")
            bankaccount = self.get_account_by_id(account_id)
            if bankaccount is None:
                print("账户不存在")
                return False
            elif bankaccount.frozen is True:
                print("账户已冻结，不能修改")
                return False
            new_user_name = input("新用户名：")
            if bankaccount.user_name == new_user_name :
                print("新用户名与旧用户名字一样！修改失败！！！")
                return False
            old_user_name = bankaccount.user_name
            bankaccount.user_name = new_user_name
            self.save_to_file()
            print("信息修改成功")
            return True
        except Exception as e:
            print(f"修改用户名失败：{e}")
            if old_user_name is not None:
                bankaccount.user_name = old_user_name
            return False

    def query_by_id(self):
        #通过账号查找用户
        try:
            search_key = input("输入账号查询：")
            bankaccount = self.get_account_by_id(search_key)
            if bankaccount is None:
                print("没有找到该账户")
                return  False
            self.show_single(bankaccount)
            return True
        except Exception as e:
            print(f"查找用户失败：{e}")
            return False

    def query_by_name(self):
        #通过用户名查找账号
        try:
            search_key = input("输入用户名查询：")
            bankaccount = self.get_account_by_name(search_key)
            if bankaccount is None:
                print("没有找到该账户")
                return  False
            self.show_single(bankaccount)
            return True
        except Exception as e:
            print(f"查找用户失败：{e}")
            return False

    def deposit(self):
        #存款
        old_balance = None# 记录修改前的余额，None表示还没修改过（写入文件失败时需要恢复）
        try:# 捕获输入或写入文件时的异常，防止程序直接崩溃
            account_id = input("账号：")
            money = float(input("存款金额："))# 若输入的不是数字会抛出ValueError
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
            old_balance = bankaccount.balance
            bankaccount.balance += money
            self.save_to_file()
            print(f"存款成功，当前余额：{bankaccount.balance}")
            return True
        except ValueError:
            print("存款失败：存款金额必须是数字！")
            return False
        except Exception as e:
            print(f"存款失败：{e}")
            if old_balance is not None:# 回滚，保证内存中的余额和文件内容一致
                bankaccount.balance = old_balance
            return False
        

    def withdraw(self):
        #取款
        old_balance = None# 记录修改前的余额，None表示还没修改过（写入文件失败时需要恢复）
        try:
            account_id = input("账号：")
            money = float(input("取款金额："))# 若输入的不是数字会抛出ValueError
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
            old_balance = bankaccount.balance
            bankaccount.balance -= money
            self.save_to_file()
            print(f"取款成功，当前余额：{bankaccount.balance}")
            return True
        except ValueError:
            print("取款失败：取款金额必须是数字！")
            return False
        except Exception as e:
            print(f"取款失败：{e}")
            if old_balance is not None:
                bankaccount.balance = old_balance# 回滚，保证内存中的余额和文件内容一致
            return False
        
    def transfer(self):
        # 转账，要求两个用户均存在于该系统
        old_from_balance = None# 记录修改前两个账户的余额，None表示还没修改过（写入文件失败时需要恢复）
        old_to_balance = None
        try:
            from_account_id = input("转出账号：")
            to_account_id = input("转入账号：")
            bankaccount_from = self.get_account_by_id(from_account_id)
            bankaccount_to = self.get_account_by_id(to_account_id)
            if bankaccount_from is None or bankaccount_to is None:
                            print("转出账户或者转入账户不存在")
                            return False
            if from_account_id == to_account_id:
                print("转出与转入的账号相同，转账失败！")
                return False
            if bankaccount_from.frozen is True or bankaccount_to.frozen is True:
                print("存在冻结账户，无法转账")
                return False
            money = float(input("转账金额："))# 若输入的不是数字会抛出ValueError
            if money <= 0:
                print("转账金额必须大于0")
                return False
            if bankaccount_from.balance < money:
                print("转出账户余额不足")
                return False
            old_from_balance = bankaccount_from.balance
            old_to_balance = bankaccount_to.balance
            bankaccount_from.balance = bankaccount_from.balance - money
            bankaccount_to.balance = bankaccount_to.balance + money
            self.save_to_file()
            print(f"转账完成，转出账户余额：{bankaccount_from.balance}")
            print(f"转账完成，转入账户余额：{bankaccount_to.balance}")
            return True
        except ValueError:
            print("转账失败：转账金额必须是数字！")
            return False
        except Exception as e:
            print(f"转账失败：{e}")
            if old_from_balance is not None and old_to_balance is not None:# 回滚，保证内存中的余额和文件内容一致
                bankaccount_from.balance = old_from_balance
                bankaccount_to.balance = old_to_balance
            return False
        

    def freeze_account(self):
        # 冻结账号
        old_bankaccount_frozen = None
        try:
            account_id = input("冻结账号：")
            bankaccount = self.get_account_by_id(account_id)
            if bankaccount is None:
                print("账户不存在")
                return False
            if bankaccount.frozen == True:
                print("用户已经处于冻结状态")
                return False
            old_bankaccount_frozen = bankaccount.frozen
            bankaccount.frozen = True
            self.save_to_file()
            print("账户已冻结")
            return True
        except Exception as e:
            print(f"冻结账号失败：{e}")
            if old_bankaccount_frozen is not None:
                bankaccount.frozen = old_bankaccount_frozen
            return False
        

    def unfreeze_account(self):
        # 解冻账号
        old_bankaccount_frozen = None
        try:
            account_id = input("解除冻结账号：")
            bankaccount = self.get_account_by_id(account_id)
            if bankaccount is None:
                print("账户不存在")
                return False
            if bankaccount.frozen == False:
                print("用户已经处于未冻结状态")
                return False
            old_bankaccount_frozen = bankaccount.frozen
            bankaccount.frozen = False
            self.save_to_file()
            print("账户解除冻结")
            return True
        except Exception as e:
            print(f"解冻用户失败：{e}")
            if old_bankaccount_frozen is not None:
                bankaccount.frozen = old_bankaccount_frozen
            return False

    def show_single(self, bankaccount):
        #展示用户信息
        if bankaccount.frozen:
            status_text = "已冻结"
        else:
            status_text = "正常"
        print(f"账号：{bankaccount.account_id}\n姓名：{bankaccount.user_name} \n 身份证：{bankaccount.id_card_number}\n性别：{bankaccount.user_sex}\n余额：{bankaccount.balance} \n状态：{status_text}\n" )

    def sort_by_balance(self):
        #给用户的金额排序（升序）
        try:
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
            print("\n=================")
            return True
        except Exception as e:
            print(f"系统运行异常：{e}")


def menu():
    #菜单
    print("\n======== 银行账户管理系统 ========")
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
    print("================================")
    choice = input("请输入选项：")
    return choice


def main():
    bank_system = BankSystem()#建立一个对象（列表）
    try :
        while True:
            choice = menu()
            if choice == "0":
                print("退出系统")
                break
            elif choice == "1":
                bank_system.create_account()
            elif choice == "2":
                bank_system.delete_account()
            elif choice == "3":
                bank_system.modify_account()
            elif choice == "4":
                bank_system.query_by_id()
            elif choice == "5":
                bank_system.query_by_name()
            elif choice == "6":
                bank_system.deposit()
            elif choice == "7":
                bank_system.withdraw()
            elif choice == "8":
                bank_system.transfer()
            elif choice == "9":
                bank_system.freeze_account()
            elif choice == "10":
                bank_system.unfreeze_account()
            elif choice == "11":
                bank_system.sort_by_balance()
            else:
                print("输入无效，请重新选择")
    except Exception as e:
            # 其它未知异常
            print(f"系统运行异常：{e}")

if __name__ == "__main__":
    main()
