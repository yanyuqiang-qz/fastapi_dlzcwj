import jwt
from passlib.context import CryptContext
from typing import Optional
from datetime import timedelta,datetime
import os

SECRET_KEY=os.getenv('SECRET_KEY')
ALGORITHM=os.getenv('ALGORITHM')

pass_wod=CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def cate_token_jwt(data:dict,expires_delta:Optional[timedelta]=None) ->str :
    to_encode=data.copy()
    if expires_delta:
        expires=datetime.utcnow()+expires_delta
    else:
        expires=datetime.utcnow()+timedelta(minutes=15)

    to_encode.update({'exp':expires})
    token_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return token_jwt