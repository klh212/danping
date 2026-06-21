from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError
from common.exc_handler import (
    http_exception_handler,
    integrity_error_handler,
    validation_exception_handler,
    business_exception_handler,
    global_unknown_exception_handler,
    BusinessException
)

def register_exception_handlers(app):
    """
    统一注册全局所有异常处理器
    """
    # 1. FastAPI 原生 HTTPException（鉴权401、404等）
    app.add_exception_handler(HTTPException, http_exception_handler)
    # 2. Pydantic 请求参数校验异常
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    # 3. 自定义业务异常 BusinessException
    app.add_exception_handler(BusinessException, business_exception_handler)
    # 4. 数据库完整性约束异常（唯一键重复）
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    # 5. 全局兜底未知系统异常（必须最后一行）
    app.add_exception_handler(Exception, global_unknown_exception_handler)