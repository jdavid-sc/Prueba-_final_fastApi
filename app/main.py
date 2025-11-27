from fastapi import FastAPI
from app.routers import waiter, kitchen
from app.database import engine, Base

app = FastAPI(title="Sistema de Pedidos")

Base.metadata.create_all(bind=engine)

app.include_router(waiter.router)
app.include_router(kitchen.router)

@app.get("/")
def root():
    return {"message": "API funcionando!"}
