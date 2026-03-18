import sqlite3
import os

# 确保在正确的目录中
print('当前目录:', os.getcwd())

# 连接到 SQLite 数据库
try:
    conn = sqlite3.connect('db.sqlite3')
    print('成功连接到数据库')
    cursor = conn.cursor()
    
    # 查看所有表
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print('数据库中的表:', tables)
    
    # 查看 auth_app_customuser 表的结构
    try:
        cursor.execute("PRAGMA table_info(auth_app_customuser);")
        columns = cursor.fetchall()
        print('\nauth_app_customuser 表的结构:')
        for column in columns:
            print(column)
        
        # 查看 auth_app_customuser 表中的数据
        cursor.execute("SELECT * FROM auth_app_customuser;")
        users = cursor.fetchall()
        print('\nauth_app_customuser 表中的数据:')
        print('用户数量:', len(users))
        for user in users:
            print(user)
    except sqlite3.OperationalError as e:
        print('错误:', e)
    
    # 关闭连接
    conn.close()
    print('成功关闭数据库连接')
except Exception as e:
    print('错误:', e)
