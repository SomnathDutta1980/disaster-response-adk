from datetime import datetime,timedelta
from jose import jwt
SECRET="change-me";ALG="HS256"
def create_token(user):
    return jwt.encode({"sub":user,"exp":datetime.utcnow()+timedelta(hours=1)},SECRET,algorithm=ALG)
