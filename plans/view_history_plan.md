# 浏览历史模块开发计划

## 概述
根据数据库 `view_history` 表结构，参照 `favorite` 收藏模块的代码风格和项目结构，创建浏览历史的完整 CRUD 功能。

---

## 数据库表结构（已存在）

```sql
CREATE TABLE `view_history` (
  `id` INT AUTO_INCREMENT NOT NULL COMMENT '浏览记录主键',
  `user_id` INT NOT NULL COMMENT '浏览用户ID，关联user表',
  `news_id` INT NOT NULL COMMENT '浏览新闻ID，关联news表',
  `createTime` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '浏览时间',
  `updateTime` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_user_news` (`user_id`,`news_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户新闻浏览历史表';
```

---

## 需要创建/修改的文件

### 1. 新建 `models/view_history.py` — 浏览历史模型

参照 `models/favorite.py` 风格，继承 `Base` 基类（自动包含 `create_time`、`update_time`）。

```python
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, UniqueConstraint
from models.Base import Base

class ViewHistory(Base):
    __tablename__ = "view_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="浏览记录主键")
    user_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="浏览用户ID，关联user表")
    news_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="浏览新闻ID，关联news表")

    __table_args__ = (
        UniqueConstraint("user_id", "news_id", name="uk_user_news"),
    )
```

### 2. 新建 `crud/view_history.py` — 浏览历史 CRUD 操作

参照 `crud/favorite.py` 风格，提供四个方法：

| 方法 | 说明 |
|------|------|
| `add_view_history(user_id, news_id, db)` | 添加浏览记录。若已存在则更新 `update_time`（使用 `INSERT ... ON DUPLICATE KEY UPDATE` 或先查后更新） |
| `get_view_history_list(user_id, page, page_size, db)` | 分页查询浏览历史列表，关联 `News` 表获取新闻详情，按浏览时间倒序 |
| `delete_view_history(user_id, news_id, db)` | 删除单条浏览记录 |
| `clear_all_view_history(user_id, db)` | 清空用户所有浏览记录 |

### 3. 新建 `routers/view_history.py` — 浏览历史 API 路由

参照 `routers/favorite.py` 风格，提供四个接口：

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/view_history/add` | 添加浏览记录（Body 传 `newsId`） |
| GET | `/view_history/list` | 分页查询浏览历史列表（Query 传 `page`, `pageSize`） |
| DELETE | `/view_history/remove` | 删除单条浏览记录（Query 传 `newsId`） |
| DELETE | `/view_history/clear` | 清空所有浏览记录 |

所有接口均需登录认证（`Depends(get_current_user)`）。

### 4. 修改 `main.py` — 注册新路由

在 `main.py` 中添加：
```python
from routers import view_history
app.include_router(view_history.router)
```

---

## 接口详细设计

### POST `/view_history/add`
- 请求体：`{ "newsId": int }`
- 功能：添加或更新浏览记录（若已存在则刷新 `update_time`）
- 返回：`{ "code": 200, "msg": "添加浏览记录成功", "data": null }`

### GET `/view_history/list`
- 参数：`page`（默认1）, `pageSize`（默认10，最大100）
- 功能：分页返回用户浏览历史，按浏览时间倒序，包含新闻标题、封面、分类等信息
- 返回：
```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "list": [
      {
        "id": 1,
        "title": "新闻标题",
        "description": "简介",
        "image": "封面图",
        "publisher": "发布者",
        "category": "分类",
        "readCount": 100,
        "viewTime": "2023-08-01 12:00:00"
      }
    ],
    "total": 10,
    "hasMore": false
  }
}
```

### DELETE `/view_history/remove`
- 参数：`newsId`（Query）
- 功能：删除指定新闻的浏览记录
- 返回：`{ "code": 200, "msg": "删除浏览记录成功", "data": null }`
- 若记录不存在，返回 `{ "code": 400, "msg": "浏览记录不存在", "data": null }`

### DELETE `/view_history/clear`
- 功能：清空用户所有浏览记录
- 返回：`{ "code": 200, "msg": "成功删除N条浏览记录", "data": null }`

---

## 关键设计决策

1. **浏览记录去重**：数据库已设置 `(user_id, news_id)` 联合唯一索引。添加时若已存在，采用"先查询后更新 `update_time`"策略，而非报错。
2. **列表分页**：与收藏列表一致，使用 `offset/limit` 分页，关联 `News` 表获取新闻详情，按 `create_time` 倒序排列。
3. **代码风格一致性**：严格遵循 `favorite` 模块的命名规范、导入方式、错误处理和返回格式。
