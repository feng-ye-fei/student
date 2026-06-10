# '''
# 生成虚拟学生数据插入数据库脚本
# student(name,sno,sex,age,class)
# '''
# # 1. 导入pymysql库
# import pymysql
# import random
#
# # 1. 百家姓列表（常用姓氏）
# surname_list = [
#     "赵", "钱", "孙", "李", "周", "吴", "郑", "王", "冯", "陈",
#     "褚", "卫", "蒋", "沈", "韩", "杨", "朱", "秦", "尤", "许",
#     "何", "吕", "施", "张", "孔", "曹", "严", "华", "金", "魏",
#     "陶", "姜", "戚", "谢", "邹", "喻", "柏", "水", "窦", "章",
#     "云", "苏", "潘", "葛", "奚", "范", "彭", "郎", "鲁", "韦"
# ]
# # 2. 名字汉字（男女通用）
# # 扩充后海量名字用字（男女通用，大幅减少重名）
# name_char = [
#     # 原有保留
#     "伟", "芳", "娜", "强", "磊", "敏", "静", "杰", "娟", "涛",
#     "明", "超", "丽", "平", "刚", "艳", "勇", "慧", "鑫", "婷",
#     # 男生常用字
#     "浩", "宇", "轩", "泽", "宸", "翰", "逸", "辰", "恒", "博",
#     "睿", "峰", "凯", "骏", "航", "毅", "栋", "辉", "鹏", "哲",
#     "峻", "霖", "彬", "诚", "康", "旭", "岩", "扬", "韬", "君",
#     # 女生常用字
#     "欣", "萱", "怡", "晴", "雨", "彤", "瑶", "琪", "玥", "菲",
#     "妍", "沁", "岚", "茹", "蔓", "芷", "芮", "汐", "芸", "婵",
#     "瑾", "姝", "嫣", "柔", "菁", "菡", "洛", "柠", "霏", "莺"
# ]
#
# # 3. 专业 + 分配两位专业编码（一一对应）
# major_code_map = {
#     "智能": "01",
#     "物联": "02",
#     "信管": "03",
#     "传媒": "04",
#     "应用": "05",
#     "土木": "06"
# }
#
# # 4. 生成所有班级列表，同时保存 班级全名、专业编码、班级数字
# class_info_list = []
# for major_name, major_code in major_code_map.items():
#     # 每个专业3个班：1、2、3班，格式补0成01/02/03
#     for class_num in [1, 2, 3]:
#         class_no_str = f"{class_num:02d}"  # 班级两位号
#         class_full = f"26{major_name}{class_num}班"
#         # 存入元组：(班级全名, 专业两位编码, 班级两位号)
#         class_info_list.append((class_full, major_code, class_no_str))
#
# #随机生成姓名（1姓氏+1~2名字汉字）
# def get_random_name():
#     #随机取一个姓氏
#     surname=random.choice(surname_list)
#     #随机决定名字是1个字还是2个字
#     name_length=random.choice([1,2])
#     name_part=""
#     for _ in range(name_length):
#         name_part+=random.choice(name_char)
#     full_name=surname+name_part
#     return full_name
#
# #随机性别
# def get_random_sex():
#     return random.choice(["男","女"])
#
# #随机年龄
# def get_random_age():
#     return random.randint(18,22)
#
# # 存放所有待插入的学生数据，每条是元组 (name, sno, sex, age, clazz)
# student_data_list = []
#
# #遍历每一个班级信息
# for class_full_name,major_code,class_no in class_info_list:
#     #一个班循环50次，序号01~50
#     for seq in range(1,51):
#         # 本班序号补两位 1→01 ... 50→50
#         seq_str = f"{seq:02d}"
#         # 拼接完整学号：202606 + 专业编码 + 班级号 + 序号
#         sno = f"202606{major_code}{class_no}{seq_str}"
#
#         # 调用工具函数生成基础信息
#         name = get_random_name()
#         sex = get_random_sex()
#         age = get_random_age()
#
#         # 打包一条学生数据
#         one_stu = (name, sno, sex, age, class_full_name)
#         student_data_list.append(one_stu)
#
# # 1. 配置数据库连接参数
# DB_HOST = "localhost"
# DB_PORT = 3306
# DB_USER = "root"        # 你的mysql账号
# DB_PWD = "your_password" # 请修改为你的MySQL密码
# DB_NAME = "student_manager" # 存放student表的库
#
# # 2. 建立连接、创建游标
# try:
#     # 建立连接
#     conn = pymysql.connect(
#         host=DB_HOST,
#         port=DB_PORT,
#         user=DB_USER,
#         password=DB_PWD,
#         database=DB_NAME,
#         charset="utf8mb4"  # 支持完整中文、生僻字
#     )
#     # 创建游标，用来执行sql语句
#     cursor = conn.cursor()
#     print("数据库连接成功，开始批量插入...")
#
#     # 编写插入SQL模板，%s是pymysql占位符，顺序对应(name,sno,sex,age,clazz)
#     insert_sql="""
#                INSERT INTO student(name,sno,sex,age,`class`)
#                VALUES(%s,%s,%s,%s,%s) \
#                """
#
#     # executemany 批量执行，一次性把整个列表数据插入，效率极高
#     cursor.executemany(insert_sql,student_data_list)
#
#     # 提交事务：MySQL InnoDB引擎必须commit才会真正落库
#     conn.commit()
#
#     print(f"插入完成！成功写入 {cursor.rowcount} 条学生数据")
#
#
# except Exception as e:
#     # 出错回滚，防止一半数据插入一半失败
#     conn.rollback()
#     print("插入失败，已回滚！错误详情：", e)
# finally:
#     # 无论成功失败，最后一定关闭资源
#     if 'cursor' in locals() and cursor:
#         cursor.close()
#     if 'conn' in locals() and conn:
#         conn.close()
#     print("数据库连接已关闭")