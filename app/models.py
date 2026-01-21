from sqlalchemy import Column, Integer, String

from .db import Base


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    telefone = Column(String(20), nullable=False)
    cpf = Column(String(14), nullable=False, unique=True, index=True)
    placa_carro = Column(String(10), nullable=False, index=True)
