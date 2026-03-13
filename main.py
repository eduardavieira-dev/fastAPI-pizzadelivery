from fastapi import FastAPI

# Criando a instância do aplicativo
app = FastAPI()

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

# Para rodar o servidor:
# uvicorn main:app --reload 
# python3 -m uvicorn main:app --reload

# endpoint:
# /orders


# Rest API
# Get -> leitura/pegar
# Post -> enviar/criar
# Put/Patch -> atualizar/editar
# Delete -> deletar