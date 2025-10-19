from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from sqlalchemy import text

DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_NAME=os.getenv("DB_NAME")

SQL_URL=f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine=create_engine(
    SQL_URL,
    pool_size=10,
    max_overflow=10,
    pool_recycle=3600
)

session_factory = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base=declarative_base()

def get_db():
    db=session_factory()
    try:
        yield db
    finally:
        db.close()


from sqlalchemy.exc import OperationalError
def test_connection():
    try:
        # 1. 创建引擎
        engine = create_engine(SQL_URL)
        # 2. 测试连接（执行一个简单查询）
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print(f"✅ 数据库连接成功! 测试查询结果: {result.scalar()}")
        # 3. 连接成功：返回引擎对象（供后续建表使用）
        return engine
    except OperationalError as e:
        print(f"❌ 数据库连接失败: {str(e)}（可能是数据库不存在/账号密码错误）")
        raise  # 抛出异常，阻止应用启动（也可以用exit()直接退出）
    except Exception as e:
        print(f"❌ 未知错误: {str(e)}")
        raise