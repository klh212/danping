from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError
from config.settings import DEBUG_MODE

# 自定义业务异常
class BusinessException(Exception):
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message


async def http_exception_handler(request: Request, exc: HTTPException):
    """
    处理 HTTPException 异常
    """
    # HTTPException 通常是业务逻辑主动抛出的, data 保持 None
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None
        }
    )


async def integrity_error_handler(request: Request, exc: IntegrityError):
    """
    处理数据库完整性约束错误（唯一键重复、外键不存在等）
    """
    error_msg = str(exc.orig)
    # 开发环境展示原始SQL错误，生产屏蔽详情
    if DEBUG_MODE:
        msg = f"数据库约束异常: {error_msg}"
    else:
        if "Duplicate entry" in error_msg:
            msg = "数据已存在，请勿重复提交"
        else:
            msg = "数据保存失败，请检查数据合法性"

    return JSONResponse(
        status_code=400,
        content={
            "code": 400,
            "message": msg,
            "data": None
        }
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    处理请求参数校验失败（Pydantic校验不通过）
    """
    err_info = exc.errors()[0]
    field = err_info["loc"][-1]
    raw_msg = err_info["msg"]
    if DEBUG_MODE:
        msg = f"参数校验失败，字段 [{field}]：{raw_msg}"
    else:
        msg = "请求参数格式错误，请检查入参"

    return JSONResponse(
        status_code=400,
        content={
            "code": 400,
            "message": msg,
            "data": None
        }
    )


async def business_exception_handler(request: Request, exc: BusinessException):
    """
    处理自定义业务异常
    """
    return JSONResponse(
        status_code=200,
        content={
            "code": exc.code,
            "message": exc.message,
            "data": None
        }
    )


async def global_unknown_exception_handler(request: Request, exc: Exception):
    """
    兜底捕获所有未预知系统异常
    """
    if DEBUG_MODE:
        detail = str(exc)
        msg = f"服务器未知异常：{detail}"
    else:
        msg = "服务器内部异常，请稍后重试"

    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": msg,
            "data": None
        }
    )