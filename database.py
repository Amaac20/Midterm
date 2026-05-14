from sqlmodel import SQLModel, create_engine
engine = create_engine("sqlite:///usuarios.db")
def crear_bd():
    SQLModel.metadata.create_all(engine)