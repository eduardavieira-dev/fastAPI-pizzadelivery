from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["Autenticação"])

@auth_router.get("/")
async def autenticar():
    """
    Endpoint para autenticar um usuário.
    """
    return {"message": "Autenticando usuário", "authenticated": False}