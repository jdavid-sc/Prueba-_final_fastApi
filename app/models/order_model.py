from sqlalchemy import Column, Integer, String, Enum # type: ignore
from app.database import Base # type: ignore
from app.utils.status import OrderStatus # type: ignore

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    mesa = Column(String, nullable=False)
    descripcion = Column(String, nullable=False)
    estado = Column(Enum(OrderStatus), default=OrderStatus.CREADO)
