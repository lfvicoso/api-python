from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .db import Base, SessionLocal, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Controle de Clientes e Placas")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/cliente", response_model=schemas.ClienteOut, status_code=status.HTTP_201_CREATED)
def create_cliente(
    payload: schemas.ClienteCreate, db: Session = Depends(get_db)
):
    existing = crud.get_cliente_by_cpf(db, payload.cpf)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="CPF já cadastrado.",
        )
    return crud.create_cliente(db, payload)


@app.put("/cliente/{cliente_id}", response_model=schemas.ClienteOut)
def update_cliente(
    cliente_id: int, payload: schemas.ClienteUpdate, db: Session = Depends(get_db)
):
    cliente = crud.get_cliente(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado.")
    if payload.cpf:
        existing = crud.get_cliente_by_cpf(db, payload.cpf)
        if existing and existing.id != cliente_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="CPF já cadastrado.",
            )
    return crud.update_cliente(db, cliente, payload)


@app.delete("/cliente/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = crud.get_cliente(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado.")
    crud.delete_cliente(db, cliente)
    return None


@app.get("/cliente/{cliente_id}", response_model=schemas.ClienteOut)
def get_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = crud.get_cliente(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado.")
    return cliente


@app.get("/consulta/final-placa/{numero}", response_model=list[schemas.ClienteOut])
def list_by_final_placa(numero: str, db: Session = Depends(get_db)):
    return crud.list_clientes_by_final_placa(db, numero)
