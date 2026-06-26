# 项目整体架构
```
用户 / Swagger / 简单前端
        ↓
FastAPI API 层
        ↓
认证鉴权 / 限流 / 请求日志中间件
        ↓
业务服务层
  ├── AuthService          用户登录与 JWT 鉴权
  ├── ModelService         模型注册与版本管理
  ├── TaskService          推理任务提交与状态查询
  ├── LogDiagnosisService  日志异常诊断
  ├── TraceService         任务链路追踪
  └── MetricsService       慢请求、失败率、p95 统计
        ↓
MySQL / PostgreSQL + Redis
        ↓
Celery Worker 异步执行层
        ↓
日志异常检测模型 / 诊断规则 / 可选报告生成模块
```

## 数据库层

项目使用 SQLAlchemy 2.0 ORM：

- `app/db/session.py`：创建 `engine`、`SessionLocal`，并提供 FastAPI 依赖 `get_db`
- `app/db/base.py`：定义并汇总 `Base.metadata`
- `app/models/`：存放 ORM 模型

在路由或服务中使用数据库会话：

```python
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db


DbSession = Annotated[Session, Depends(get_db)]
```

## Alembic 初始化和迁移说明

安装依赖：

```bash
pip install -r requirements.txt
```

初始化 Alembic：

```bash
alembic init alembic
```

修改 `alembic/env.py`，让 Alembic 读取项目配置和 ORM metadata：

```python
from app.core.config import settings
from app.db.base import Base

config.set_main_option("sqlalchemy.url", settings.database_url)
target_metadata = Base.metadata
```

生成首个迁移文件：

```bash
alembic revision --autogenerate -m "create initial tables"
```

执行迁移：

```bash
alembic upgrade head
```

后续模型变更流程：

```bash
alembic revision --autogenerate -m "describe model changes"
alembic upgrade head
```
