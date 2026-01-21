from sqlalchemy.orm import Session

from . import models, schemas


def create_cliente(db: Session, payload: schemas.ClienteCreate) -> models.Cliente:
    cliente = models.Cliente(**payload.model_dump())
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


def get_cliente(db: Session, cliente_id: int) -> models.Cliente | None:
    return db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()


def get_cliente_by_cpf(db: Session, cpf: str) -> models.Cliente | None:
    return db.query(models.Cliente).filter(models.Cliente.cpf == cpf).first()


def update_cliente(
    db: Session, cliente: models.Cliente, payload: schemas.ClienteUpdate
) -> models.Cliente:
    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(cliente, key, value)
    db.commit()
    db.refresh(cliente)
    return cliente


def delete_cliente(db: Session, cliente: models.Cliente) -> None:
    db.delete(cliente)
    db.commit()


def list_clientes_by_final_placa(db: Session, numero: str) -> list[models.Cliente]:
    pattern = f"%{numero}"
    return (
        db.query(models.Cliente)
        .filter(models.Cliente.placa_carro.like(pattern))
        .all()
    )
