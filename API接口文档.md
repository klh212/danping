
# Danping 后端 API 接口文档

---

## 目录

1. [用户模块](#1-用户模块)
2. [影视资讯模块](#2-影视资讯模块)
3. [收藏模块](#3-收藏模块)
4. [浏览历史模块](#4-浏览历史模块)
5. [AI对话模块](#5-ai对话模块)

---

## 基础信息

- **服务地址**: `http://localhost:8000`
- **认证方式**: JWT Token（登录后返回，放置在请求头 `Authorization: Bearer <token>`）
- **响应格式**: JSON

---

## 1. 用户模块

### 1.1 用户注册

**接口路径**: `POST /user/register`

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `username` | string | 是 | 用户名 |
| `password` | string | 是 | 密码 |

**请求示例**:
```json
{
    "username": "testuser",
    "password": "123456"
}
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "用户注册成功",
    "data": {
        "userInfo": {
            "id": 1,
            "username": "testuser",
            "bio": null,
            "avatar": null
        }
    }
}
```

**失败响应** (400):
```json
{
    "code": 400,
    "message": "用户已存在",
    "data": null
}
```

---

### 1.2 用户登录

**接口路径**: `POST /user/login`

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `username` | string | 是 | 用户名 |
| `password` | string | 是 | 密码 |

**请求示例**:
```json
{
    "username": "testuser",
    "password": "123456"
}
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "登录成功",
    "data": {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "userInfo": {
            "id": 1,
            "username": "testuser",
            "bio": null,
            "avatar": null,
            "gender": null
        }
    }
}
```

**失败响应** (401):
```json
{
    "code": 401,
    "message": "用户名或密码错误",
    "data": null
}
```

---

### 1.3 修改用户信息

**接口路径**: `PUT /user/info`

**认证要求**: 需要登录（Bearer Token）

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `username` | string | 否 | 用户名 |
| `bio` | string | 否 | 个人简介 |
| `avatar` | string | 否 | 头像URL |
| `gender` | string | 否 | 性别 |

**请求示例**:
```json
{
    "bio": "这是我的个人简介",
    "gender": "male"
}
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "修改用户信息成功",
    "data": {
        "userInfo": {
            "id": 1,
            "username": "testuser",
            "bio": "这是我的个人简介",
            "avatar": null,
            "gender": "male"
        }
    }
}
```

---

### 1.4 修改密码

**接口路径**: `PUT /user/password`

**认证要求**: 需要登录（Bearer Token）

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `old_password` | string | 是 | 旧密码 |
| `new_password` | string | 是 | 新密码 |

**请求示例**:
```json
{
    "old_password": "123456",
    "new_password": "654321"
}
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "密码修改成功",
    "data": null
}
```

**失败响应** (400):
```json
{
    "code": 400,
    "message": "当前密码错误",
    "data": null
}
```

---

## 2. 影视资讯模块

### 2.1 获取资讯列表

**接口路径**: `GET /news/list`

**请求参数**:

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| `category` | string | 是 | - | 资讯分类 |
| `pageNum` | int | 否 | 1 | 页码 |
| `pageSize` | int | 否 | 1 | 每页条数，最大100 |

**请求示例**:
```
GET /news/list?category=movie&pageNum=1&pageSize=10
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "新闻列表查询成功",
    "data": {
        "list": [
            {
                "id": 1,
                "title": "电影资讯标题",
                "publisher": "发布者",
                "category": "movie",
                "readCount": 100,
                "image": "https://example.com/image.jpg",
                "content": "资讯内容...",
                "createTime": "2024-01-01 12:00:00"
            }
        ],
        "total": 100,
        "hasMore": true
    }
}
```

---

### 2.2 获取资讯详情

**接口路径**: `GET /news/detail/{id}`

**路径参数**:

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `id` | int | 是 | 资讯ID |

**请求示例**:
```
GET /news/detail/1
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "新闻详情查询成功",
    "data": {
        "id": 1,
        "title": "电影资讯标题",
        "publisher": "发布者",
        "category": "movie",
        "readCount": 101,
        "image": "https://example.com/image.jpg",
        "content": "资讯内容...",
        "createTime": "2024-01-01 12:00:00",
        "relatedNews": [
            {
                "id": 2,
                "title": "相关资讯标题",
                "image": "https://example.com/image2.jpg"
            }
        ]
    }
}
```

**失败响应** (400):
```json
{
    "code": 400,
    "message": "资讯详情不存在",
    "data": null
}
```

---

## 3. 收藏模块

### 3.1 检查收藏状态

**接口路径**: `GET /favorite/check`

**认证要求**: 需要登录（Bearer Token）

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `id` | int | 是 | 资讯ID（别名news_id） |

**请求示例**:
```
GET /favorite/check?id=1
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "查询收藏状态成功",
    "data": true
}
```

---

### 3.2 添加收藏

**接口路径**: `POST /favorite/add`

**认证要求**: 需要登录（Bearer Token）

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `newsId` | int | 是 | 新闻ID |

**请求示例**:
```json
{
    "newsId": 1
}
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "收藏成功",
    "data": true
}
```

---

### 3.3 取消收藏

**接口路径**: `DELETE /favorite/remove`

**认证要求**: 需要登录（Bearer Token）

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `newsId` | int | 是 | 新闻ID |

**请求示例**:
```
DELETE /favorite/remove?newsId=1
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "取消收藏成功",
    "data": null
}
```

**失败响应** (400):
```json
{
    "code": 400,
    "message": "未收藏该新闻",
    "data": null
}
```

---

### 3.4 获取收藏列表

**接口路径**: `GET /favorite/list`

**认证要求**: 需要登录（Bearer Token）

**请求参数**:

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| `page` | int | 否 | 1 | 页码，最小值1 |
| `pageSize` | int | 否 | 10 | 每页条数，1-100 |

**请求示例**:
```
GET /favorite/list?page=1&pageSize=10
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "list": [
            {
                "id": 1,
                "title": "收藏的新闻标题",
                "image": "https://example.com/image.jpg",
                "category": "movie",
                "createTime": "2024-01-01 12:00:00"
            }
        ],
        "total": 10,
        "page": 1,
        "pageSize": 10
    }
}
```

---

### 3.5 清空所有收藏

**接口路径**: `DELETE /favorite/clear`

**认证要求**: 需要登录（Bearer Token）

**成功响应** (200):
```json
{
    "code": 200,
    "message": "成功删除5条收藏记录",
    "data": null
}
```

---

## 4. 浏览历史模块

### 4.1 添加浏览记录

**接口路径**: `POST /view_history/add`

**认证要求**: 需要登录（Bearer Token）

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `newsId` | int | 是 | 新闻ID |

**请求示例**:
```json
{
    "newsId": 1
}
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "添加浏览记录成功",
    "data": true
}
```

---

### 4.2 获取浏览历史列表

**接口路径**: `GET /view_history/list`

**认证要求**: 需要登录（Bearer Token）

**请求参数**:

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| `page` | int | 否 | 1 | 页码，最小值1 |
| `pageSize` | int | 否 | 10 | 每页条数，1-100 |

**请求示例**:
```
GET /view_history/list?page=1&pageSize=10
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "list": [
            {
                "id": 1,
                "title": "浏览过的新闻标题",
                "image": "https://example.com/image.jpg",
                "category": "movie",
                "viewTime": "2024-01-01 12:00:00"
            }
        ],
        "total": 20,
        "page": 1,
        "pageSize": 10
    }
}
```

---

### 4.3 删除单条浏览记录

**接口路径**: `DELETE /view_history/remove`

**认证要求**: 需要登录（Bearer Token）

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `newsId` | int | 是 | 新闻ID |

**请求示例**:
```
DELETE /view_history/remove?newsId=1
```

**成功响应** (200):
```json
{
    "code": 200,
    "message": "删除浏览记录成功",
    "data": null
}
```

**失败响应** (400):
```json
{
    "code": 400,
    "message": "浏览记录不存在",
    "data": null
}
```

---

### 4.4 清空所有浏览记录

**接口路径**: `DELETE /view_history/clear`

**认证要求**: 需要登录（Bearer Token）

**成功响应** (200):
```json
{
    "code": 200,
    "message": "成功删除10条浏览记录",
    "data": null
}
```

---

## 5. AI对话模块

### 5.1 流式对话接口

**接口路径**: `POST /chat`

**认证要求**: 需要登录（Bearer Token）

**请求体**:

| 字段名 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `user_id` | int | 是 | 用户ID |
| `message` | string | 是 | 用户消息内容 |

**请求示例**:
```json
{
    "user_id": 1,
    "message": "推荐一部好看的电影"
}
```

**成功响应** (200):

响应类型: `text/event-stream`

```
data: 好的，我来为你推荐一部电影...
data: 《肖申克的救赎》是一部非常经典的电影...
data: 
```

---

## 错误响应格式

```json
{
    "code": 错误码,
    "message": "错误描述",
    "data": null
}
```

---

## 认证说明

除注册和登录接口外，其他接口均需要在请求头中携带 JWT Token：

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## 状态码说明

| 状态码 | 说明 |
| :--- | :--- |
| 200 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权（token无效或未登录） |
| 500 | 服务器内部错误 |
