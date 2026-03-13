from fastapi import APIRouter

order_router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

@order_router.get("/")
async def get_orders():
    """"
    Endpoint para obter a lista de pedidos. Todas as rotas de pedidos precisam de autenticação.
    """
    return {"message": "Lista de pedidos"}