from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select

from database import engine, crear_bd
from models import Usuario
from security import generar_hash, verificar_password

app = FastAPI()

@app.on_event("startup")
def inicio():
    crear_bd()

@app.post("/register")
def register(username: str, password: str):
    with Session(engine) as session:

        usuario = session.exec(
            select(Usuario).where(Usuario.username == username)
        ).first()

        if usuario:
            raise HTTPException(
                status_code=400,
                detail="Usuario existente"
            )

        nuevo_usuario = Usuario(
            username=username,
            hashed_password=generar_hash(password)
        )

        session.add(nuevo_usuario)
        session.commit()

        return {"mensaje": "Usuario registrado"}

@app.post("/login")
def login(username: str, password: str):
    with Session(engine) as session:

        usuario = session.exec(
            select(Usuario).where(Usuario.username == username)
        ).first()

        if not usuario:
            raise HTTPException(
                status_code=404,
                detail="Usuario no encontrado"
            )

        if not verificar_password(password, usuario.hashed_password):
            raise HTTPException(
                status_code=401,
                detail="Contraseña incorrecta"
            )

        return {"mensaje": "Login exitoso"}