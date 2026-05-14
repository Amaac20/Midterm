from passlib.context import CryptContext
from dotenv import load_dotenv
import os

load_dotenv()

PEPPER = os.getenv("PEPPER")

pwd = CryptContext(schemes=["bcrypt"])

def generar_hash(password):
    return pwd.hash(password + PEPPER)

def verificar_password(password, hashed):
    return pwd.verify(password + PEPPER, hashed)