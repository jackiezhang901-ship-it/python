# FastAPI 工程级项目

这是一个完整的 FastAPI 工程级项目模板，包含用户认证、数据库集成、API 路由等核心功能。

## 项目结构

```
fast_api/
├── app/
│   ├── __init__.py
│   ├── main.py              # 应用入口
│   ├── config.py            # 配置管理
│   ├── database.py          # 数据库配置
│   ├── security.py          # 安全认证
│   ├── models/              # 数据库模型
│   │   ├── __init__.py
│   │   └── user.py
│   ├── schemas/             # Pydantic 模型
│   │   ├── __init__.py
│   │   └── user.py
│   └── api/                 # API 路由
│       ├── __init__.py
│       ├── auth.py          # 认证路由
│       └── users.py         # 用户路由
├── .env.example             # 环境变量示例
├── requirements.txt         # 项目依赖
└── README.md               # 项目文档
```

## 功能特性

- 用户注册和登录
- JWT 认证
- 密码加密存储
- 用户管理
- 数据库集成
- CORS 支持
- API 文档自动生成
- 环境变量配置
- 完整的类型提示

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并根据需要修改配置：

```bash
cp .env.example .env
```

### 3. 运行应用

```bash
uvicorn app.main:app --reload
```

应用将在 `http://localhost:8000` 启动。

### 4. 访问 API 文档

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API 端点

### 认证
- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息

### 用户管理
- `GET /api/users/` - 获取用户列表（需要超级用户权限）
- `GET /api/users/{user_id}` - 获取指定用户信息
- `PUT /api/users/{user_id}` - 更新用户信息
- `DELETE /api/users/{user_id}` - 删除用户（需要超级用户权限）

## 开发指南

### 添加新模型

1. 在 `app/models/` 目录下创建新的模型文件
2. 继承 `Base` 类并定义表结构
3. 在 `app/schemas/` 目录下创建对应的 Pydantic 模型

### 添加新路由

1. 在 `app/api/` 目录下创建新的路由文件
2. 使用 `APIRouter` 创建路由
3. 在 `app/main.py` 中注册新路由

## 配置说明

主要配置项位于 `app/config.py`，可以通过环境变量覆盖：

- `APP_NAME`: 应用名称
- `APP_VERSION`: 应用版本
- `DEBUG`: 调试模式
- `DATABASE_URL`: 数据库连接字符串
- `SECRET_KEY`: JWT 密钥
- `BACKEND_CORS_ORIGINS`: 允许的 CORS 源

## 技术栈

- FastAPI: Web 框架
- SQLAlchemy: ORM
- Pydantic: 数据验证
- JWT: 认证
- Uvicorn: ASGI 服务器
- SQLite: 数据库（可替换为其他数据库）

## 许可证

MIT License
