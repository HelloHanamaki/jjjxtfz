# 工业互联网平台

## 项目概述

这是一个工业互联网平台，包含以下功能模块：
- **金融服务管理**：发布和管理贷款、保险、融资产品
- **集采集销管理**：集体采购和销售管理
- **物流管理**：物流信息管理
- **共享制造**：制造资源共享管理
- **交易管理**：交易信息管理

## 技术栈

### 前端
- Vue 3 + TypeScript
- Element Plus UI库
- Vue Router
- Pinia 状态管理
- Axios 网络请求

### 后端
- Django 5.0
- Django REST Framework
- JWT 认证
- MySQL 数据库

## 快速开始

### 本地开发环境

#### 前端
```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

#### 后端
```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 运行数据库迁移
python manage.py migrate

# 创建管理员用户
python create_admin_user.py

# 启动开发服务器
python manage.py runserver
```

### 部署到生产环境

#### 1. 服务器准备
- 购买云服务器（推荐2核4G以上配置）
- 安装Ubuntu 20.04 LTS或更高版本
- 开放端口：80（HTTP）、443（HTTPS）、22（SSH）、8000（后端API）

#### 2. 安装依赖
```bash
# 更新系统
apt update && apt upgrade -y

# 安装必要的软件
apt install -y python3 python3-pip python3-venv nginx mysql-server git curl

# 安装Node.js
curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
apt install -y nodejs
```

#### 3. 部署项目
```bash
# 克隆代码
mkdir -p /var/www/industry-platform
cd /var/www/industry-platform
git clone https://gitee.com/big-steamed-rolls/industry-platform

# 部署后端
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 配置数据库
mysql_secure_installation
mysql -u root -p
CREATE DATABASE industry_platform DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'industry'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON industry_platform.* TO 'industry'@'localhost';
FLUSH PRIVILEGES;
EXIT;

# 修改数据库配置
nano industry_platform/settings.py

# 运行迁移
python manage.py migrate

# 创建管理员用户
python create_admin_user.py

# 部署前端
cd ../frontend
npm install
npm run build
```

#### 4. 配置服务

##### 后端服务
```bash
# 安装Gunicorn
pip install gunicorn

# 创建systemd服务文件
nano /etc/systemd/system/industry-backend.service
```

```
[Unit]
Description=Industry Platform Backend
After=network.target

[Service]
User=root
WorkingDirectory=/var/www/industry-platform/backend
ExecStart=/var/www/industry-platform/backend/venv/bin/gunicorn --workers 3 --bind 0.0.0.0:8000 industry_platform.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
```

##### Nginx配置
```bash
# 创建Nginx配置文件
nano /etc/nginx/sites-available/industry-platform
```

```
server {
    listen 80;
    server_name 你的服务器IP;

    location / {
        root /var/www/industry-platform/frontend/dist;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

##### 启动服务
```bash
# 启用Nginx配置
ln -s /etc/nginx/sites-available/industry-platform /etc/nginx/sites-enabled/

# 测试Nginx配置
nginx -t

# 启动服务
systemctl daemon-reload
systemctl start industry-backend
systemctl enable industry-backend
systemctl restart nginx
```

## 访问地址

- **前端系统**：http://你的服务器IP/
- **管理后台**：http://你的服务器IP/admin
- **后端API**：http://你的服务器IP:8000/api/

## 登录信息

- **手机号**：17332393871
- **密码**：123456

## 项目结构

```
industry-platform/
├── backend/              # 后端代码
│   ├── admin_app/        # 管理员应用
│   ├── auth_app/         # 认证应用
│   ├── backend_admin/    # 后台管理
│   ├── collective_purchasing/  # 集采集销
│   ├── finance/          # 金融服务
│   ├── industry_platform/ # 项目配置
│   ├── logistics/        # 物流管理
│   ├── shared_manufacturing/ # 共享制造
│   ├── trading/          # 交易管理
│   ├── requirements.txt  # 依赖文件
│   └── manage.py         # 管理脚本
├── frontend/             # 前端代码
│   ├── public/           # 静态资源
│   ├── src/              # 源代码
│   │   ├── assets/       # 资源文件
│   │   ├── components/   # 组件
│   │   ├── router/       # 路由
│   │   ├── store/        # 状态管理
│   │   ├── views/        # 页面
│   │   ├── App.vue       # 根组件
│   │   └── main.ts       # 入口文件
│   ├── package.json      # 依赖配置
│   └── vite.config.ts    # Vite配置
└── README.md             # 项目说明
```

## 后续更新迭代

### 1. 代码更新
```bash
# 进入项目目录
cd /var/www/industry-platform

# 拉取最新代码
git pull

# 更新后端
cd backend
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
systemctl restart industry-backend

# 更新前端
cd ../frontend
npm install
npm run build
systemctl restart nginx
```

### 2. 数据库备份
```bash
# 定期备份数据库
mysqldump -u industry -p industry_platform > backup_$(date +%Y%m%d).sql
```

### 3. 监控和维护
- **系统监控**：使用云服务提供商的监控工具
- **日志监控**：设置日志分析工具
- **定期更新**：定期更新系统和依赖包
- **性能优化**：根据使用情况调整服务器配置

## 常见问题

### 1. 502 Bad Gateway
- 检查后端服务是否运行
- 检查Nginx配置是否正确
- 检查端口是否开放

### 2. 数据库连接失败
- 检查数据库服务是否运行
- 检查数据库配置是否正确
- 检查数据库用户权限

### 3. 前端页面空白
- 检查前端构建是否成功
- 检查Nginx配置是否正确
- 检查静态资源路径

### 4. API调用失败
- 检查后端服务是否运行
- 检查API路径是否正确
- 检查CORS配置

## 技术支持

如果在使用过程中遇到任何问题，请联系技术支持。

---

**版本**：1.0.0
**更新时间**：2026-03-18
**作者**：工业互联网平台开发团队