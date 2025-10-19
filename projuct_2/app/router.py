from fastapi import APIRouter,Depends,File,UploadFile
from sqlalchemy.orm import Session
from .pymodel import UserLogin,UserRegister,ResponseModel
from .utils import pass_wod,cate_token_jwt
from .model import User
from .basemodel import get_db
from datetime import timedelta
import os
from typing import Optional

ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES'))

router=APIRouter(
    prefix='/api',
    tags=['api']
)

#登录请求的接口
@router.post('/login',response_model=ResponseModel)
async def login(
        user:UserLogin,
        db: Session = Depends(get_db)
):
    username=db.query(User).filter(User.username==user.username).first()
    if not username:
        return ResponseModel(code=400,message="用户名或者密码错误")
    if not pass_wod.verify(user.password,username.password):
        return ResponseModel(code=400, message="用户名或者密码错误")

    access_token_expires=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token=cate_token_jwt(
        data={"sub":user.username},
        expires_delta=access_token_expires
    )
    return ResponseModel(
        code=200,
        message="登录成功",
        data={"access_token":access_token,"token_type":"Bearer"}
    )

#注册请求的接口
@router.post('/register',response_model=ResponseModel)
async def register(
        user:UserRegister,
        db: Session = Depends(get_db)
):
    username=db.query(User).filter(User.username==user.username).first()
    if username:
        return ResponseModel(code=400,message="用户名已经存在")

    hashed_password=pass_wod.hash(user.password)
    new_user=User(
        username=user.username,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return ResponseModel(
        code=200,
        message="注册成功"
    )

#文件上传请求的接口
@router.post('/relevant',response_model=ResponseModel)
async def relevant(
        file:UploadFile=File(...),
        filename:Optional[str]=None
):
    Folder="Folder_binary"
    if not os.path.exists(Folder):
        os.makedirs(Folder)
    file_filename=filename if filename else file.filename
    file_filename=os.path.basename(file_filename)
    file_path=os.path.join(Folder,file_filename)
    with open(file_path,'wb') as f:
        f.write(await file.read())

    return ResponseModel(
        code=200,
        message="文件上传成功"
    )