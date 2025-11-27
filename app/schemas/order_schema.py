from pydantic import BaseModel
from app.utils.status import OrderStatus

class OrderCreate(BaseModel):
    mesa: str
    descripcion: str

class OrderResponse(BaseModel):
    id: int
    mesa: str
    descripcion: str
    estado: OrderStatus

    class Config:
        orm_mode = True

class OrderUpdate(BaseModel):
    mesa: str | None = None
    descripcion: str | None = None

