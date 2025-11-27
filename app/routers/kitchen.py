from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models.order_model import Order
from app.utils.status import OrderStatus
from app.schemas.order_schema import OrderResponse
from app.database import get_db

router = APIRouter(prefix="/cocina", tags=["Cocina"])


@router.get("/pendientes", response_model=list[OrderResponse])
def listar_pendientes(db: Session = Depends(get_db)):
    return db.query(Order).filter(Order.estado == OrderStatus.CREADO).all()


@router.put("/tomar/{order_id}", response_model=OrderResponse)
def tomar_orden(order_id: int, db: Session = Depends(get_db)):
    orden = db.query(Order).filter(Order.id == order_id).first()
    orden.estado = OrderStatus.EN_PROCESO
    db.commit()
    return orden


@router.put("/listar/{order_id}", response_model=OrderResponse)
def marcar_listo(order_id: int, db: Session = Depends(get_db)):
    orden = db.query(Order).filter(Order.id == order_id).first()
    orden.estado = OrderStatus.LISTO
    db.commit()
    return orden
