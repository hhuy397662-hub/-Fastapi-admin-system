from fastapi import FastAPI

from database import engine, Base
from v1.auth import router as auth_router
from v1.users import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="企业级 FastAPI 后台管理系统",
    version="1.0",
    description=(
        "基于 FastAPI 的 RESTful 接口服务：用户注册、登录（JWT）、用户列表/详情与信息修改。"
        " 使用 SQLAlchemy ORM、Pydantic 校验，并自动生成 OpenAPI 文档。"
        " 下方分组、接口说明、参数描述均为中文。"
    ),
    openapi_tags=[
        {
            "name": "认证",
            "description": "用户注册、登录（JWT）相关接口。",
        },
        {
            "name": "用户管理",
            "description": "用户列表、详情与信息修改。",
        },
    ],
    swagger_ui_parameters={
        "deepLinking": True,
        "displayRequestDuration": True,
        "filter": True,
        "tryItOutEnabled": True,
    },
)

app.include_router(auth_router, prefix="/api/v1/auth", tags=["认证"])
app.include_router(user_router, prefix="/api/v1/users", tags=["用户管理"])


@app.get("/", summary="健康检查", description="服务是否在线。")
def root():
    return {"message": "服务运行正常", "docs": "/docs", "redoc": "/redoc"}