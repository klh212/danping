
# Danping - 影视资讯平台

一个基于 Vue 3 + FastAPI 构建的现代化影视资讯平台，提供影视资讯浏览、收藏管理、浏览历史记录和 AI 对话推荐功能。

## 功能特性

- **用户管理** - 用户注册、登录、信息修改、密码重置
- **影视资讯** - 分类浏览、详情查看、相关推荐
- **收藏功能** - 收藏资讯、取消收藏、收藏列表管理
- **浏览历史** - 记录浏览记录、历史列表管理
- **AI 对话** - 智能推荐、流式对话交互

## 技术栈

### 前端 (Danping-vue)
- **框架**: Vue 3 (Composition API)
- **构建工具**: Vite
- **状态管理**: Pinia
- **路由**: Vue Router
- **HTTP 客户端**: Axios
- **UI 样式**: TailwindCSS 3

### 后端 (Danping-py)
- **框架**: FastAPI
- **数据库**: SQLite + SQLAlchemy (Async)
- **缓存**: Redis
- **认证**: JWT
- **AI 集成**: 火山引擎 Ark API

## 项目结构

```
Danping/
├── Danping-vue/          # 前端项目
│   ├── src/
│   │   ├── api/          # API 请求封装
│   │   ├── views/        # 页面组件
│   │   ├── router/       # 路由配置
│   │   ├── stores/       # 状态管理
│   │   └── utils/        # 工具函数
│   └── package.json
├── Danping-py/           # 后端项目
│   ├── routers/          # API 路由
│   ├── crud/             # 数据操作层
│   ├── models/           # 数据库模型
│   ├── schemas/          # 数据验证
│   ├── utils/            # 工具函数
│   ├── config/           # 配置文件
│   ├── common/           # 公共模块
│   └── main.py           # 应用入口
├── API接口文档.md        # API 接口文档
└── README.md
```

## 快速开始

### 前置要求

- Python 3.11+
- Node.js 18+
- Redis (可选，用于缓存)

### 后端启动

```bash
# 进入后端目录
cd Danping-py

# 安装依赖
pip install poetry
poetry install

# 运行开发服务器
poetry run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务启动后访问: http://localhost:8000

### 前端启动

```bash
# 进入前端目录
cd Danping-vue

# 安装依赖
npm install

# 运行开发服务器
npm run dev
```

前端服务启动后访问: http://localhost:5173

### 生产构建

**前端构建**
```bash
cd Danping-vue
npm run build
```

## API 文档

完整的 API 接口文档请查看: [API接口文档.md](API接口文档.md)

启动后端服务后，也可通过以下地址访问自动生成的 Swagger 文档:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 功能模块

### 1. 用户模块
- 注册新用户
- 用户登录（JWT 认证）
- 修改用户信息
- 修改密码

### 2. 影视资讯模块
- 分类获取资讯列表
- 获取资讯详情
- 相关资讯推荐

### 3. 收藏模块
- 添加/取消收藏
- 检查收藏状态
- 获取收藏列表
- 清空收藏

### 4. 浏览历史模块
- 记录浏览历史
- 获取历史列表
- 删除历史记录
- 清空历史

### 5. AI 对话模块
- 流式对话接口
- 智能推荐服务

## 配置说明

### 后端配置

后端配置文件位于 `Danping-py/config/settings.py`，主要配置项：

- `DATABASE_URL`: 数据库连接地址
- `REDIS_URL`: Redis 连接地址（缓存用）
- `SECRET_KEY`: JWT 密钥
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token 过期时间
- `ARK_API_KEY`: 火山引擎 Ark API 密钥

### 前端配置

前端 API 地址配置在 `Danping-vue/src/utils/request.js` 中。

## 开发规范

### 代码风格

- **前端**: 使用 ESLint + Prettier
- **后端**: 使用 Black + isort

### Git 规范

- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `style`: 代码格式
- `refactor`: 重构
- `test`: 测试

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件
