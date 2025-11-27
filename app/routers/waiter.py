from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.order_schema import OrderCreate, OrderResponse, OrderUpdate
from app.models.order_model import Order
from app.utils.status import OrderStatus
from app.database import get_db

router = APIRouter(prefix="/mesero", tags=["Mesero"])

@router.post("/crear", response_model=OrderResponse)
def crear_orden(order: OrderCreate, db: Session = Depends(get_db)):
    nueva = Order(
        mesa=order.mesa,
        descripcion=order.descripcion,
        estado=OrderStatus.CREADO
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


@router.put("/finalizar/{order_id}", response_model=OrderResponse)
def finalizar_orden(order_id: int, db: Session = Depends(get_db)):
    orden = db.query(Order).filter(Order.id == order_id).first()
    orden.estado = OrderStatus.FINALIZADO
    db.commit()
    return orden


@router.put("/modificar/{order_id}", response_model=OrderResponse)
def modificar_orden(order_id: int, datos: OrderUpdate, db: Session = Depends(get_db)):
    orden = db.query(Order).filter(Order.id == order_id).first()

    if not orden:
        return {"error": "Orden no encontrada"}

    if datos.mesa is not None:
        orden.mesa = datos.mesa

    if datos.descripcion is not None:
        orden.descripcion = datos.descripcion

    db.commit()
    db.refresh(orden)

    return orden


@router.get("/orden/{order_id}", response_model=OrderResponse)
def obtener_orden(order_id: int, db: Session = Depends(get_db)):
    orden = db.query(Order).filter(Order.id == order_id).first()

    if not orden:
        return {"error": "No existe una orden con ese ID"}

    return orden

@router.get("/todas", response_model=list[OrderResponse])
def obtener_todas_las_ordenes(db: Session = Depends(get_db)):
    ordenes = db.query(Order).all()
    return ordenes
