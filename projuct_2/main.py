from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from app.basemodel import test_connection,Base
from app.router import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        # 1. 调用test_connection()：获取引擎（同时测试连接）
        engine = test_connection()  # 现在engine是SQLAlchemy的引擎对象
        # 2. 用引擎创建所有表（bind参数正确了）
        Base.metadata.create_all(bind=engine)
        print("✅ 数据库表创建成功（若表已存在则跳过）")
    except Exception as e:
        print(f"❌ 应用启动失败: {str(e)}")
        raise  # 确保启动失败时退出
    yield  # 应用关闭时的清理逻辑（如关闭引擎，可选）

app = FastAPI(
    title='fastapi应用',
    description='这是一个非常简单的fastapi后端应用',
    version='1.0.0',
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Todo API 正在运行"}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)