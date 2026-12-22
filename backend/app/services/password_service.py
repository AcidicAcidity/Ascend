from  passlib.context import CryptContext
from sqlalchemy.util.deprecations import deprecated

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password: str, hash_password: str):
    return pwd_context.verify(password, hash_password)
