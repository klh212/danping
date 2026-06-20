from typing import Any

# 成功统一返回
def success(data: Any = None, msg: str = "操作成功", code: int = 200):
    return {
        "code": code,
        "msg": msg,
        "data": data
    }

# 失败统一返回
def fail(code: int, msg: str):
    return {
        "code": code,
        "msg": msg,
        "data": None
    }