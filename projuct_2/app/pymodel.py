from pydantic import BaseModel,Field,constr
from typing import Optional

#这个是注册的验证请求
class UserRegister(BaseModel):
    #用户名的
    username:str=Field(
        ...,
        max_length=6,
        pattern=r'^[a-zA-Z0-9\u4e00-\u9fa5]+$',
        description="用户名至少6位，包含字母、数字或中文"
    )
    #密码的
    password:constr(min_length=6)

#这个是登录的验证请求
class UserLogin(BaseModel):
    username:str
    password:str

#这个是token验证响应
class Token(BaseModel):
    access_token:str
    token_type:str

#这个是统一响应的
class ResponseModel(BaseModel):
    code:int
    message:str
    data:Optional[dict]=None