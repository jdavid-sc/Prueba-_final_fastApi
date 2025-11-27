from enum import Enum

class OrderStatus(str, Enum):
    CREADO = "CREADO"
    EN_PROCESO = "EN_PROCESO"
    LISTO = "LISTO"
    FINALIZADO = "FINALIZADO"
