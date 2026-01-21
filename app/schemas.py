from pydantic import BaseModel, ConfigDict, Field


class ClienteBase(BaseModel):
    nome: str = Field(min_length=1, max_length=120)
    telefone: str = Field(min_length=1, max_length=20)
    cpf: str = Field(min_length=11, max_length=14)
    placa_carro: str = Field(min_length=5, max_length=10)


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=1, max_length=120)
    telefone: str | None = Field(default=None, min_length=1, max_length=20)
    cpf: str | None = Field(default=None, min_length=11, max_length=14)
    placa_carro: str | None = Field(default=None, min_length=5, max_length=10)


class ClienteOut(ClienteBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
